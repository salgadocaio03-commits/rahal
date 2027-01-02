"""Roda todos os testes em sequência e diz quais passaram. Uso: python3 tests/rodar_todos.py"""
import subprocess, sys, os, time
aqui = os.path.dirname(os.path.abspath(__file__))
testes = ['test_versao.py', 'test_passeio.py', 'test_controles.py', 'test_combate.py', 'test_fuga.py', 'test_cidade.py', 'test_estresse.py', 'test_cpu.py', 'test_fps.py']
res = []
for t in testes:
    t0 = time.time(); r = subprocess.run([sys.executable, os.path.join(aqui, t)], capture_output=True, text=True)
    print(f'--- {t} ({time.time() - t0:.0f} s)'); print(r.stdout[-3000:]); print(r.stderr[-2000:]) if r.returncode else None
    res.append((t, r.returncode == 0))
print('\nRESUMO'); [print(('passou  ' if ok else 'FALHOU  ') + t) for t, ok in res]
sys.exit(0 if all(ok for _, ok in res) else 1)
