import heapq, itertools, math
ROM_E = [("Arad","Zerind",75),("Arad","Sibiu",140),("Arad","Timisoara",118),("Zerind","Oradea",71),("Oradea","Sibiu",151),
("Timisoara","Lugoj",111),("Lugoj","Mehadia",70),("Mehadia","Dobreta",75),("Dobreta","Craiova",120),("Craiova","Rimnicu Vilcea",146),
("Craiova","Pitesti",138),("Sibiu","Fagaras",99),("Sibiu","Rimnicu Vilcea",80),("Rimnicu Vilcea","Pitesti",97),("Fagaras","Bucharest",211),
("Pitesti","Bucharest",101),("Bucharest","Giurgiu",90),("Bucharest","Urziceni",85),("Urziceni","Hirsova",98),("Hirsova","Eforie",86),
("Urziceni","Vaslui",142),("Vaslui","Iasi",92),("Iasi","Neamt",87)]
SLD = {"Arad":366,"Bucharest":0,"Craiova":160,"Dobreta":242,"Eforie":161,"Fagaras":178,"Giurgiu":77,"Hirsova":151,"Iasi":226,"Lugoj":244,
"Mehadia":241,"Neamt":234,"Oradea":380,"Pitesti":98,"Rimnicu Vilcea":193,"Sibiu":253,"Timisoara":329,"Urziceni":80,"Vaslui":199,"Zerind":374}
ADJ = {}
for a,b,c in ROM_E:
    ADJ.setdefault(a,[]).append((b,c)); ADJ.setdefault(b,[]).append((a,c))
def best_first(start, mode, goal="Bucharest", verbose=False):
    cnt = itertools.count()
    fr = [(SLD[start] if mode!='ucs' else 0, next(cnt), start, 0, [start])]
    order=[]
    while fr:
        f,_,n,g,path = heapq.heappop(fr)
        order.append((n,g,f))
        if n==goal: return path,g,order
        for m,c in ADJ[n]:
            if len(path)>1 and m==path[-2] and mode=='greedy': pass
            g2=g+c
            f2 = {'astar':g2+SLD[m],'greedy':SLD[m],'ucs':g2}[mode]
            if mode=='greedy' and m in path: continue
            heapq.heappush(fr,(f2,next(cnt),m,g2,path+[m]))
    return None
if __name__=="__main__":
    for s in ["Arad","Craiova","Oradea","Sibiu","Timisoara","Lugoj","Zerind","Dobreta","Mehadia"]:
        for mode in ['astar','greedy','ucs']:
            p,g,o = best_first(s,mode)
            print(f"{mode:6} {s:10} cost={g} path={'-'.join(p)}")
            if mode=='astar': print("    expanded:", [(n,g,f) for n,g,f in o])
    print("Craiova children:", [(m,c,c+SLD[m]) for m,c in ADJ['Craiova']])
