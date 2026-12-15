#!/usr/bin/env python3
"""Offline post-run verifier. Trust channel acquisition is an operator prerequisite.
A receipt ZIP beside the payload is NOT an independent anchor. No network here.
"""
import argparse,base64,io,json,sys,zipfile
from datetime import datetime,timezone
from pathlib import Path
from cloud_harness import digest,encoded,need,timestamp,validate_metadata,REPO
import portable_phase as portable

def verify(anchor,artifact,run,archive,out,identity,observed):
 need(run['status']=='completed' and run['conclusion']=='success','run-not-completed-successfully')
 need(run.get('path')=='.github/workflows/qualification-artifacts.yml','qualification-workflow-required')
 need(timestamp(run['updated_at'])<=timestamp(observed),'capture-before-completion')
 need(anchor['identity']==identity,'external-channel-identity')
 declared=anchor['github_artifact']
 meta=validate_metadata(artifact,run,identity,declared['artifact_id'],declared['artifact_digest'],observed)
 need(declared['expires_at']==meta['expires_at'],'expiration-changed-since-job-output')
 archive=portable.safe_absolute(archive);out=portable.safe_absolute(out)
 body=portable.legacy.read_regular(archive.parent,archive.name,portable.MAX_BYTES+100_000)[0]
 need(digest(body)==declared['artifact_digest'],'archive-vs-api-and-channel-digest')
 # ZIP is the service transport wrapper; its SHA is NOT the inner TAR's SHA.
 with zipfile.ZipFile(io.BytesIO(body)) as z:
  members=z.infolist();need(len(members)==1 and members[0].filename=='capsule.tar','exact-single-zip-member')
  member=members[0];need(member.file_size<=portable.MAX_BYTES and not member.is_dir() and not member.flag_bits&1,'zip-budget-or-encryption')
  packet=z.read(member)
 raw=base64.b64decode(anchor['receipt_b64'],validate=True)
 need(len(raw)<=128_000 and digest(raw)==anchor['receipt_sha256'],'external-receipt-digest')
 trust=portable.strict_json(raw)
 need(trust['identity']==identity and trust['packet_sha256']==anchor['packet_sha256']==digest(packet),'external-packet-identity-digest')
 out.mkdir(mode=0o700)
 (out/'capsule.tar').write_bytes(packet);(out/'receipt-from-verified-channel.json').write_bytes(raw)
 manifest=portable.restore(out/'capsule.tar',out/'receipt-from-verified-channel.json',out/'restored',identity)
 result={'archive_and_packet_exact':True,'file_count':len(manifest['files']),'metadata':meta,'retention_observed':False,'activation':False,'trust_limit':'Requires authenticated log/job-output acquisition; offline inputs alone do not prove GitHub provenance or download time.'}
 (out/'result.json').write_bytes(encoded(result));return result

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 for key in ('anchor','artifact','run','archive','out'):ap.add_argument('--'+key,type=Path,required=True)
 for key in ('expected-sha','expected-run','expected-attempt'):ap.add_argument('--'+key,required=True)
 a=ap.parse_args();root=Path(__file__).resolve().parent
 a.out=portable.safe_absolute(a.out)
 need(a.out.parent.is_dir() and not a.out.is_relative_to(root) and not a.out.exists(),'fresh-output-outside-tool-required')
 i={'repository':REPO,'base_sha':a.expected_sha,'run_id':a.expected_run,'attempt':a.expected_attempt,'target':'disk-simulated-only'};portable.valid_identity(i)
 result=verify(*[portable.strict_json(p.read_bytes()) for p in (a.anchor,a.artifact,a.run)],a.archive,a.out,i,datetime.now(timezone.utc).isoformat().replace('+00:00','Z'))
 print(json.dumps(result,indent=2))
if __name__=='__main__':main()
