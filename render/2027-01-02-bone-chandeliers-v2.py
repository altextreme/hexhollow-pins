"""v2 of 2027-01-02-bone-chandeliers.py: same drawing, right text column moved left so it ends inside the 64 px margin."""
src = open('render/2027-01-02-bone-chandeliers.py', encoding='utf-8').read()
assert src.count('(530, ') == 2
exec(compile(src.replace('(530, ', '(514, '), 'bone-chandeliers-v2', 'exec'))
