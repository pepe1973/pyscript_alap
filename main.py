from pyscript import when, document # type: ignore
from beolvas import kocsik

kcs = document.getElementById("kocsi-csere")
kep = document.getElementById("kep")
szamlalo = 0

@when("click", kcs)
def kocsiCsere():
	global szamlalo
	szamlalo += 1
	if szamlalo % 2 == 0:
		kep.src = kocsik[0]
	else:
		kep.src = kocsik[1]
