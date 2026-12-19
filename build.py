# Junta src/app.html y src/bank.js en index.html (un solo archivo que funciona sin servidor).
# Uso: python3 build.py
from pathlib import Path
root = Path(__file__).parent
app = (root / 'src/app.html').read_text(encoding='utf-8')
bank = (root / 'src/bank.js').read_text(encoding='utf-8')
(root / 'index.html').write_text(app.replace('/*BANK*/', bank.replace('</', '<\\/')), encoding='utf-8')
print('index.html listo')
