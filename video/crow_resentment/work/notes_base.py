import json
N={"sections":[["Hook: the stone, the grudge begins",1,2],["The obsession: watching, attacking, waiting",3,7],["Weeks into winter",8,10],["The crow wastes away",11,12],["The fall",13,13],["The reveal: the grudge did it",14,15],["The lesson: rumination, and it is you",16,20],["Share line",21,21],["Call to action (end card)",22,22]]}
json.dump(N,open("notes_sections.json","w"),indent=1)
