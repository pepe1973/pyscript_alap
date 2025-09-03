from pyscript import document # type: ignore

kocsik = []

with open("tartalom.txt") as f:
	for elem in f:
		kocsik.append(elem.strip())

elso = document.getElementById("elso")

elso.innerText = f"Hello World War {2 + 66}!"
elso.style.color = "green"
elso.style.fontSize = "2em"