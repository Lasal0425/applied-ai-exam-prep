import math
def label_tree(t, prefix="A"):
    """returns list of (label, subtree)"""
    return [(prefix+str(i+1) if prefix=="A" else prefix+str(i+1), c) for i,c in enumerate(t)]
def minimax(t, is_max=True):
    if isinstance(t,(int,float)): return t
    vals=[minimax(c, not is_max) for c in t]
    return max(vals) if is_max else min(vals)
def alphabeta(t, is_max=True, a=-math.inf, b=math.inf, lab="", pruned=None, visited=None):
    if isinstance(t,(int,float)):
        visited.append(lab); return t
    v = -math.inf if is_max else math.inf
    for i,c in enumerate(t):
        cl = (lab+str(i+1)) if lab else "A"+str(i+1)
        if lab=="" : cl="A"+str(i+1)
        else: cl=lab+str(i+1)
        cv = alphabeta(c, not is_max, a, b, cl, pruned, visited)
        if is_max:
            v=max(v,cv); a=max(a,v)
        else:
            v=min(v,cv); b=min(b,v)
        if a>=b:
            for j in range(i+1,len(t)):
                pruned.append(lab+str(j+1) if lab else "A"+str(j+1))
            break
    return v
def run(t, name, root_max=True):
    pr=[]; vis=[]
    v=alphabeta(t, root_max, lab="", pruned=pr, visited=vis)
    print(f"{name}: minimax={minimax(t,root_max)} ab={v} pruned={pr} leaves_visited={len(vis)}")
trees = {
 "lecture_quiz1":[[10,8],[4,50]],
 "lecture_quiz2":[[[10,6],[100,8]],[[1,2],[20,4]]],
 "tutorial_ab":[[13,12,3],[6,2,4],[1,2,9]],
 "aima_ab":[[3,12,8],[2,4,6],[14,5,2]],
 "new1":[[[12,5],[3,20]],[[8,100],[2,9]]],
 "new2":[[5,9,2],[7,6,8],[4,1,10]],
 "new3":[[2,7],[9,4],[1,6]],
 "new4":[[[4,8],[9,3]],[[2,6],[5,1]],[[7,10],[0,12]]],
 "ordered_good":[[8,9,10],[3,12,11],[2,15,14]],
 "ordered_bad":[[2,15,14],[3,12,11],[8,9,10]],
 "new5":[[3,17,2],[15,2,6],[4,9,3]],
}
for k,t in trees.items(): run(t,k)
# min root example
run([[3,5],[2,9]],"minroot",root_max=False)
