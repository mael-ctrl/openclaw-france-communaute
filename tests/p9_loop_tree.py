"""Serveur réemployé du lot scellé ; ajout de lenteurs/EOF, aucun moteur de cache."""
import socket, threading, hashlib, posixpath

class LoopbackTree:
    def __init__(self, files, dirs, refuse=None, interrupt=False, *, slow_reply=None, reply_delay=0, retr_final="226 complete"):
        self.retr_final = retr_final
        self.files, self.dirs = files, dirs
        self.refuse, self.interrupt = refuse, interrupt
        self.slow_reply, self.reply_delay = slow_reply, reply_delay
        self.peer_closed = threading.Event()
        self.commands, self.transfers, self.errors = [], [], []
        self.position = ''
        self.partial = threading.Event()
        self.release = threading.Event()
        self.stop = threading.Event()
        self.listener = socket.socket()
        self.listener.bind(('127.0.0.1',0)); self.listener.listen(1)
        self.listener.settimeout(.1)
        self.port = self.listener.getsockname()[1]
        self.thread = threading.Thread(target=self.serve)
        self.thread.start()

    def serve(self):
        pasv = None
        try:
            while not self.stop.is_set():
                try: conn,_ = self.listener.accept(); break
                except socket.timeout: continue
            else: return
            with conn:
                conn.settimeout(3)
                with conn.makefile('rb') as stream:
                    def reply(text):
                        if self.reply_delay: self.stop.wait(self.reply_delay)
                        if text.startswith(self.slow_reply or '\0'):
                            conn.sendall((text[:3]+'-start\r\n').encode())
                            for _ in range(120):
                                if self.stop.wait(.005): return
                                conn.sendall(b'progress\r\n')
                        conn.sendall((text+'\r\n').encode())
                    reply('220 private loopback fixture')
                    while not self.stop.is_set():
                        line = stream.readline()
                        if not line:
                            self.peer_closed.set(); break
                        cmd = line.decode('utf-8').rstrip('\r\n')
                        verb,_,arg = cmd.partition(' ')
                        self.commands.append([verb,'<synthetic>' if verb=='PASS' else arg])
                        target = posixpath.normpath(posixpath.join(self.position,arg)) if arg else self.position
                        if self.refuse == (verb,arg):
                            reply('450 explicit fixture refusal'); continue
                        if verb=='USER': reply('331 synthetic password')
                        elif verb=='PASS': reply('230 ok')
                        elif verb=='TYPE': reply('200 binary')
                        elif verb=='CWD':
                            if arg.startswith('/') or target not in self.dirs: reply('550 absent directory')
                            else: self.position=target; reply('250 changed')
                        elif verb=='MKD':
                            if arg.startswith('/'): reply('550 absolute path refused')
                            else: self.dirs.add(target); reply('257 created')
                        elif verb=='PASV':
                            if pasv: pasv.close()
                            pasv=socket.socket(); pasv.bind(('127.0.0.1',0)); pasv.listen(1); pasv.settimeout(3)
                            port=pasv.getsockname()[1]
                            reply(f'227 passive (127,0,0,1,{port//256},{port%256})')
                        elif verb in ('STOR','RETR'):
                            if arg.startswith('/') or target.startswith('../'):
                                reply('550 path escaped'); continue
                            if verb=='RETR' and target not in self.files:
                                reply('550 missing file'); continue
                            assert pasv is not None
                            if verb=='STOR': assert '/' not in arg
                            reply('150 data opening')
                            data,_=pasv.accept(); pasv.close(); pasv=None
                            with data:
                                data.settimeout(3)
                                if verb=='RETR':
                                    body=self.files[target]; data.sendall(body)
                                elif self.interrupt and (self.interrupt is True or target == self.interrupt):
                                    body=data.recv(2); self.files[target]=body
                                    self.partial.set(); self.release.wait(5)
                                else:
                                    chunks=[]
                                    while True:
                                        chunk=data.recv(65536)
                                        if not chunk: break
                                        chunks.append(chunk)
                                    body=b''.join(chunks); self.files[target]=body
                            self.transfers.append(dict(verb=verb,path=target,bytes=len(body),hex=body.hex(),sha256=hashlib.sha256(body).hexdigest()))
                            if self.interrupt and verb=='STOR' and (self.interrupt is True or target == self.interrupt): reply('426 interrupted STOR')
                            else: reply(self.retr_final if verb=='RETR' else '226 complete')
                        elif verb=='QUIT': reply('221 bye'); break
                        else: reply('500 unsupported fixture command')
        except (ConnectionResetError,BrokenPipeError): self.peer_closed.set()
        except Exception as e: self.errors.append(repr(e))
        finally:
            if pasv: pasv.close()
            self.listener.close()

    def close(self):
        self.release.set(); self.stop.set(); self.thread.join(4)
        assert not self.thread.is_alive(), 'fixture server still alive'
        assert not self.errors, self.errors

