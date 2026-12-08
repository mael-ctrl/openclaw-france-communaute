#!/usr/bin/env python3
"""Alignement IA ciblé du kit OpenClaw, stdlib, aucun script du kit exécuté.
ZIP32 strict sans préambule/descripteur/ZIP64. Les non-cibles sont recopiées
comme enregistrements bruts, jamais recompressées. DEFLATE stocké de la cible
construit directement (RFC1951): déterminisme indépendant de zlib/horloge.
CLI fermé sur les trois préimages publiées et le script candidat exact.
"""
import argparse, binascii, hashlib, io, json, shutil, struct, zipfile
from pathlib import Path
TARGET='scripts/mise-a-jour.sh'
ZIP_SHA='5bb993a0d68396c70b15d27f7caa9dc70809b188be19c805418d86794208d6ff'
SUMS_SHA='d73119a2e9834c9dd24e9d26c60da2df32985cea7ff21a49eb6854d7aa315df8'
OLD_SCRIPT_SHA='df2890375434d2d736907fc4f6c5aea348e0fe1e85bda07454405893f6a94ef3'
SCRIPT_SHA='03e3b0866b45ceb3581b5d3d3ae7c83d87f10970710e435c7f9eb171b661bdab'
def digest(data):return hashlib.sha256(data).hexdigest()
def check(ok,msg):
    if not ok: raise ValueError(msg)
def read(path):
    check(path.is_file() and not path.is_symlink(),'Fichier absent/lié: '+str(path))
    check(path.stat().st_size<=2_000_000,'Entrée trop grande')
    return path.read_bytes()
def deflate_stored(data):
    blocks=[data[i:i+65535] for i in range(0,len(data),65535)] or [b'']
    return b''.join(bytes([int(i==len(blocks)-1)])+struct.pack('<HH',len(b),len(b)^65535)+b for i,b in enumerate(blocks))
def records(data):
    check(len(data)<=2_000_000,'ZIP trop grand')
    e=data.rfind(b'PK\x05\x06');check(e>=0 and e+22<=len(data),'EOCD absent')
    sig,disk,cd_disk,n_disk,n,cd_size,cd_at,clen=struct.unpack_from('<4s4H2IH',data,e)
    check(disk==cd_disk==0 and n_disk==n and 0<n<100,'ZIP32 mono-volume seulement')
    check(e+22+clen==len(data) and cd_at+cd_size==e,'Queue/préambule non admis')
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        infos=z.infolist();check(len(infos)==n and len({i.filename for i in infos})==n,'Membres dupliqués')
        check(sum(i.file_size for i in infos)<2_000_000,'Expansion trop grande')
        check(z.testzip() is None,'CRC incorrect')
        pos=cd_at;local=0;rows=[]
        for i in infos:
            check(data[pos:pos+4]==b'PK\x01\x02','Répertoire invalide')
            nl,xl,cl=struct.unpack_from('<HHH',data,pos+28);end=pos+46+nl+xl+cl
            check(end<=e,'Répertoire tronqué')
            c=data[pos:end];pos=end
            check(i.header_offset==local and i.flag_bits & 9==0 and i.compress_type in (0,8),'ZIP hors sous-ensemble')
            check(data[local:local+4]==b'PK\x03\x04','Entête local invalide')
            ln,lx=struct.unpack_from('<HH',data,local+26);h_end=local+30+ln+lx
            l_end=h_end+i.compress_size
            check(l_end<=cd_at,'Membre tronqué')
            check(struct.unpack_from('<III',data,local+14)==(i.CRC,i.compress_size,i.file_size),'Entête local incohérente')
            check(data[local+30:local+30+ln]==c[46:46+nl],'Nom local incohérent')
            rows.append((i,data[local:h_end],data[h_end:l_end],c))
            local=l_end
        check(local==cd_at and pos==e,'Octets ZIP non classés')
    return rows,data[e:]
def replace_member(data,name,replacement):
    rows,eocd=records(data)
    check(sum(i.filename==name for i,h,p,c in rows)==1,'Membre cible absent')
    local=[];central=[];offset=0
    for i,header,payload,cent in rows:
        h=bytearray(header);c=bytearray(cent)
        if i.filename==name:
            payload=deflate_stored(replacement) if i.compress_type==8 else replacement
            values=(binascii.crc32(replacement)&0xffffffff,len(payload),len(replacement))
            struct.pack_into('<III',h,14,*values);struct.pack_into('<III',c,16,*values)
        struct.pack_into('<I',c,42,offset)
        chunk=bytes(h)+payload;local.append(chunk);central.append(bytes(c));offset+=len(chunk)
    cd=b''.join(central);end=bytearray(eocd);struct.pack_into('<II',end,12,len(cd),offset)
    result=b''.join(local)+cd+end
    with zipfile.ZipFile(io.BytesIO(result)) as z:
        check(z.testzip() is None and z.read(name)==replacement,'Vérification de sortie refusée')
    return result

def comparison(before,after):
    old,oe=records(before);new,ne=records(after)
    check([r[0].filename for r in old]==[r[0].filename for r in new],'Ordre changé')
    rows=[]
    with zipfile.ZipFile(io.BytesIO(before)) as a,zipfile.ZipFile(io.BytesIO(after)) as b:
        for (i,h,p,c),(j,hh,pp,cc) in zip(old,new):
            norm=bytearray(cc);norm[42:46]=c[42:46]
            non=i.filename!=TARGET
            equal={'content_equal':a.read(i)==b.read(j),'local_record_equal':h+p==hh+pp,'compressed_stream_equal':p==pp,'central_metadata_equal_except_offset':c==norm}
            if non:check(all(equal.values()),'Non-cible modifiée: '+i.filename)
            rows.append({'path':i.filename,'target':not non,'before_sha256':digest(a.read(i)),'after_sha256':digest(b.read(j)),'before_compressed_sha256':digest(p),'after_compressed_sha256':digest(pp),**equal})
    check(oe[:12]==ne[:12] and oe[20:]==ne[20:],'Métadonnées EOCD changées')
    return {'members':rows,'count':len(rows),'non_targets_preserved':all(all(r[k] for k in ('content_equal','local_record_equal','compressed_stream_equal','central_metadata_equal_except_offset')) for r in rows if not r['target'])}

def generate(baseline,script,output):
    check(not output.exists() and not output.is_symlink(),'Sortie neuve requise')
    check('..' not in output.parts,'Traversée refusée')
    source=read(baseline/'kit-openclaw.zip');sums=read(baseline/'SHA256SUMS.txt');replacement=read(script)
    check(digest(source)==ZIP_SHA and digest(sums)==SUMS_SHA and digest(replacement)==SCRIPT_SHA,'Préimage/postimage exacte refusée')
    with zipfile.ZipFile(io.BytesIO(source)) as z:
        check(digest(z.read(TARGET))==OLD_SCRIPT_SHA,'Ancien script différent')
        for i in z.infolist():check(z.read(i)==read(baseline/'kit-openclaw'/i.filename),'Source/ZIP baseline désalignés: '+i.filename)
    for line in sums.decode('ascii').splitlines():
        expected,name=line.split('  ');check('/' not in name and name in ('kit-openclaw.zip','kit-hermes.zip'),'Somme inattendue')
        check(digest(read(baseline/name))==expected,'Somme de base incohérente')
    result=replace_member(source,TARGET,replacement);report=comparison(source,result)
    new_sums=sums.replace((ZIP_SHA+'  kit-openclaw.zip').encode(),(digest(result)+'  kit-openclaw.zip').encode())
    check(new_sums!=sums,'Sommes non renouvelées')
    check(shutil.disk_usage(output.parent).free>=200_000_000,'Réserve globale <200 Mo')
    output.mkdir(exist_ok=False)
    (output/'kit-openclaw.zip').write_bytes(result);(output/'SHA256SUMS.txt').write_bytes(new_sums)
    report.update({'zip_sha256':digest(result),'zip_bytes':len(result),'sums_sha256':digest(new_sums),'deterministic':result==replace_member(source,TARGET,replacement),'executed_kit_scripts':False})
    (output/'comparison.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    return report
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--baseline',required=True,type=Path);p.add_argument('--script',required=True,type=Path);p.add_argument('--output',required=True,type=Path);a=p.parse_args()
    try: print(json.dumps(generate(a.baseline,a.script,a.output),ensure_ascii=False))
    except (ValueError,OSError,zipfile.BadZipFile) as e:p.exit(65,str(e)+'\n')
