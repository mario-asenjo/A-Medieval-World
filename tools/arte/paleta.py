"""Paleta maestra del juego. Cada rampa va de oscuro a claro.
Las sombras viran a frío (azul violeta) y las luces a cálido."""

def _h(s):
    s = s.lstrip('#')
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))

CONTORNO = _h('1a1522')

RAMPAS = {
    # piedra fría y poco saturada: murallas, graneros, acueductos
    'piedra':  ['2b2a3a', '45465a', '666a7c', '8b909b', 'b3b6b3', 'd8d6c4'],
    # hierba apagada, para que destaquen árboles, telas y tejados
    'hierba':  ['2c4638', '456340', '63803f', '86994a', 'aab45e'],
    'follaje': ['17332f', '21503a', '2f7040', '529443', '8ab548'],
    'madera':  ['2e1f24', '4a2f2a', '6e4630', '96643c', 'bd8a52'],
    'teja':    ['4a1f2a', '7a2e2c', 'a8432e', 'cc6a3a', 'e3975a'],
    'azafran': ['8a5a1e', 'c98a22', 'f0bd3a', 'f9e07a'],
    'tierra':  ['4c3a34', '6e5440', '94744f', 'b89a68', 'd6c08e'],
    'agua':    ['223a5e', '2f5f8c', '3f8bb0', '7cc0cf', 'c9ecea'],
    'piel':    ['7a4a3a', 'b87a56', 'e0a878', 'f2cfa2'],
    'azul':    ['24304f', '35508a', '5a7fc0'],
    'lino':    ['8b8478', 'cfc8b4', 'f0ead6'],
    'hueco':   ['1a1522', '2b2a3a'],
}
RAMPAS = {k: [_h(c) for c in v] for k, v in RAMPAS.items()}

def colores():
    s = {CONTORNO}
    for r in RAMPAS.values():
        s.update(r)
    return sorted(s)

if __name__ == '__main__':
    print(len(colores()), 'colores')
