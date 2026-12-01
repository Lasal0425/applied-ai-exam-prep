from figs import *

FIGS = {}

# ------------------------------------------------------------------ Week 2 search
FIGS["romania"] = romania()
TREE15 = {"A": ["B", "C"], "B": ["D", "E"], "C": ["F", "G"], "D": ["H", "I"], "E": ["J", "K"], "F": ["L", "M"], "G": ["N", "O"]}
FIGS["tree15"] = letter_tree(TREE15, title="binary search tree A to O")
FIGS["tree15_goalK"] = letter_tree(TREE15, goal={"K"}, title="binary tree with goal K")
FIGS["tree_small"] = letter_tree({"S": ["A", "B", "C"], "A": ["D", "E"], "B": ["F"], "C": ["G", "H"]}, goal={"F"}, w=440, title="tree with goal F")
SG_N = {"S": (50, 150), "A": (190, 50), "B": (190, 250), "C": (340, 200), "G": (480, 110)}
SG_E = [("S", "A", 1), ("S", "B", 4), ("A", "B", 2), ("A", "C", 5), ("B", "C", 1), ("C", "G", 3), ("A", "G", 12)]
SG_H = {"S": 6, "A": 5, "B": 3, "C": 2, "G": 0}
FIGS["sgraph"] = graph(SG_N, SG_E, w=530, h=290, h_vals=None, start={"S"}, goal={"G"}, title="weighted graph S to G with heuristic values")
SG_H2 = {"S": 6, "A": 5, "B": 6, "C": 2, "G": 0}
FIGS["sgraph_bad"] = graph(SG_N, SG_E, w=530, h=290, h_vals=None, start={"S"}, goal={"G"}, title="weighted graph with a changed heuristic")
FIGS["loopgraph"] = graph({"A": (60, 110), "B": (200, 40), "C": (200, 180), "D": (340, 110)},
                          [("A", "B", ""), ("A", "C", ""), ("B", "D", ""), ("C", "D", ""), ("B", "C", "")], w=400, h=220, start={"A"}, goal={"D"}, title="graph with cycles")

# ------------------------------------------------------------------ Week 3 agents
FIGS["vacuum"] = vacuum("Dirty", "Dirty", "A", "two-square vacuum world, both squares dirty, agent in A")
FIGS["agent_env"] = flow({
    "ag": (20, 30, 200, 150, "Agent\n\n?", "box"),
    "env": (380, 30, 170, 150, "Environment", "box2"),
    "s": (60, 44, 120, 30, "Sensors", "box3"),
    "a": (60, 136, 120, 30, "Actuators", "box3")},
    [("env", "s", "percepts"), ("a", "env", "actions")], w=570, h=210, title="agent and environment")
FIGS["learning_agent"] = flow({
    "sens": (330, 16, 200, 40, "Sensors (percepts)", "box3"),
    "crit": (30, 16, 190, 40, "Critic", "box"),
    "le": (30, 106, 190, 40, "Learning element", "box"),
    "pg": (30, 196, 190, 40, "? (component X)", "box2"),
    "pe": (330, 106, 200, 40, "Performance element", "box"),
    "act": (330, 196, 200, 40, "Actuators (actions)", "box3")},
    [("sens", "crit", ""), ("sens", "pe", ""), ("crit", "le", "feedback"), ("le", "pe", "changes"), ("le", "pg", "learning goals"), ("pg", "act", "exploratory actions"), ("pe", "act", "")],
    w=560, h=250, title="learning agent with one component hidden")

# ------------------------------------------------------------------ Week 4 games
FIGS["g_quiz1"] = game_tree([[10, 8], [4, 50]], labels="letters", title="2-ply minimax tree")
FIGS["g_quiz2"] = game_tree([[[10, 6], [100, 8]], [[1, 2], [20, 4]]], labels="letters", title="3-ply minimax tree")
FIGS["g_tut"] = game_tree([[13, 12, 3], [6, 2, 4], [1, 2, 9]], labels="A", leafbox=False, title="tutorial alpha-beta tree")
FIGS["g_aima"] = game_tree([[3, 12, 8], [2, 4, 6], [14, 5, 2]], labels="A", leafbox=False, title="textbook alpha-beta tree")
FIGS["g_new1"] = game_tree([[[12, 5], [3, 20]], [[8, 100], [2, 9]]], labels="letters", title="3-ply minimax tree")
FIGS["g_new2"] = game_tree([[5, 9, 2], [7, 6, 8], [4, 1, 10]], labels="A", leafbox=False, title="alpha-beta tree")
FIGS["g_new3"] = game_tree([[2, 7], [9, 4], [1, 6]], labels="A", title="alpha-beta tree with 3 MIN nodes")
FIGS["g_new4"] = game_tree([[[4, 8], [9, 3]], [[2, 6], [5, 1]], [[7, 10], [0, 12]]], labels="A", title="3-ply alpha-beta tree")
FIGS["g_good"] = game_tree([[8, 9, 10], [3, 12, 11], [2, 15, 14]], labels="A", leafbox=False, title="tree ordering 1")
FIGS["g_bad"] = game_tree([[2, 15, 14], [3, 12, 11], [8, 9, 10]], labels="A", leafbox=False, title="tree ordering 2")
FIGS["g_minroot"] = game_tree([[3, 5], [2, 9]], root="min", labels="A", title="tree with MIN at the root")
FIGS["g_expecti"] = game_tree({"t": "max", "c": [
    ("a1", {"t": "chance", "c": [("0.5", {"t": "min", "c": [(None, 2), (None, 6)]}), ("0.5", {"t": "min", "c": [(None, 8), (None, 4)]})]}),
    ("a2", {"t": "chance", "c": [("0.8", {"t": "min", "c": [(None, 3), (None, 5)]}), ("0.2", {"t": "min", "c": [(None, 1), (None, 9)]})]})]},
    labels=None, title="expectiminimax tree")
FIGS["g_scale"] = game_tree({"t": "max", "c": [
    ("a1", {"t": "chance", "c": [("0.9", 2), ("0.1", 3)]}),
    ("a2", {"t": "chance", "c": [("0.9", 1), ("0.1", 4)]})]}, labels=None, title="chance tree for evaluation scaling")
FIGS["g_nonzero"] = game_tree({"t": "max", "c": [
    ("", {"t": "min", "c": [(None, "1,8"), (None, "6,2")]}),
    ("", {"t": "min", "c": [(None, "7,5"), (None, "3,0")]}),
    ("", {"t": "min", "c": [(None, "5,3"), (None, "1,10")]})]}, labels=None, w=470, title="two-player non-zero-sum tree, leaves are (x, y)")
FIGS["g_mock1"] = game_tree([[[7, 3], [6, 9]], [[1, 5], [4, 8]]], labels="letters", title="mock paper minimax tree")
FIGS["g_mock2"] = game_tree([[6, 4, 9], [3, 8, 7], [5, 10, 2]], labels="A", leafbox=False, title="mock paper alpha-beta tree")

# ------------------------------------------------------------------ Week 7 ML
FIGS["dtree_iris"] = dtree({
    "r": (300, 30, "petal length ≤ 2.45 cm?\ngini 0.667 · n = 150", "box"),
    "s": (120, 140, "Setosa\ngini 0.000 · n = 50", "box2"),
    "i": (430, 140, "petal width ≤ 1.75 cm?\ngini 0.500 · n = 100", "box"),
    "ve": (330, 245, "Versicolor\nn = 54", "box2"),
    "vi": (530, 245, "Virginica\nn = 46", "box2")},
    [("r", "s", "yes"), ("r", "i", "no"), ("i", "ve", "yes"), ("i", "vi", "no")], w=640, h=280, title="decision tree on Iris")
FIGS["elbow"] = line_chart([("", [(1, 681.4), (2, 152.3), (3, 78.9), (4, 57.2), (5, 46.5), (6, 39.0), (7, 34.3), (8, 30.2), (9, 28.0), (10, 26.1)], "s1")],
                           "number of clusters K", "inertia (WCSS)", ymax=700, title="elbow plot")
FIGS["depth_acc"] = line_chart([("training", [(1, .667), (2, .958), (3, .975), (4, .992), (5, 1.0), (6, 1.0)], "s1"),
                                ("test", [(1, .633), (2, .933), (3, .967), (4, .933), (5, .933), (6, .933)], "s2")],
                               "maximum tree depth", "accuracy", ymin=0.6, ymax=1.02, title="accuracy against tree depth")
FIGS["lr_curves"] = line_chart([("run X", [(0, 2), (10, 1.9), (20, 1.8), (30, 1.71), (40, 1.62), (50, 1.54), (60, 1.47)], "s1"),
                                ("run Y", [(0, 2), (10, .6), (20, .2), (30, .08), (40, .05), (50, .045), (60, .042)], "s2"),
                                ("run Z", [(0, 2), (10, 3.2), (20, 5.5), (30, 9), (40, 13), (50, 17), (60, 20)], "s3")],
                               "iteration", "training MSE", ymax=21, title="three gradient-descent runs")

# ------------------------------------------------------------------ Week 8 NN
FIGS["perc_tut"] = perceptron(["x1", "x2"], [3, 1], bias_w=-1, act="y = 1 if z ≥ 10, else 0", title="tutorial perceptron")
FIGS["perc_spam"] = perceptron(["x1 (!)", "x2 (links)", "x3 (free)"], [-0.1, 0.2, 0.8], bias_w=0.6, act="y = 1 if z > 0, else 0", title="spam perceptron")
FIGS["perc_gate"] = perceptron(["x1", "x2"], [1, 1], bias_w=-1.5, act="y = 1 if z > 0, else 0", title="two-input perceptron")
FIGS["perc_mock"] = perceptron(["x1", "x2", "x3"], [2, -1, 0.5], bias_w=-3, act="y = 1 if z > 0, else 0", title="mock paper perceptron")
FIGS["xor"] = scatter([(0, 0, False, "(0,0)→0"), (0, 1, True, "(0,1)→1"), (1, 0, True, "(1,0)→1"), (1, 1, False, "(1,1)→0")], w=320, h=270, title="XOR points")
FIGS["mlp342"] = mlp([3, 4, 2], names=["input (3)", "hidden (4)", "output (2)"], title="3-4-2 network")
FIGS["mlp_4_5_3_3"] = mlp([4, 5, 3, 3], w=560, names=["input (4)", "hidden (5)", "hidden (3)", "output (3)"], title="4-5-3-3 network")
FIGS["train_val"] = line_chart([("training", [(1, .62), (5, .80), (10, .88), (15, .93), (20, .96), (25, .98), (30, .99), (35, .995), (40, 1.0)], "s1"),
                                ("validation", [(1, .60), (5, .77), (10, .85), (15, .88), (20, .885), (25, .87), (30, .85), (35, .83), (40, .81)], "s2")],
                               "epoch", "accuracy", ymin=0.5, ymax=1.0, xticks=[1, 5, 10, 15, 20, 25, 30, 35, 40], title="training and validation accuracy")

# ------------------------------------------------------------------ Week 9 CNN
IMG5 = [[1, 1, 1, 0, 0], [0, 1, 1, 1, 0], [0, 0, 1, 1, 1], [0, 0, 1, 1, 0], [0, 1, 1, 0, 0]]
K3 = [[1, 0, 1], [0, 1, 0], [1, 0, 1]]
FIGS["conv_tut"] = grids([(IMG5, "Image", {(i, j) for i in range(3) for j in range(3)}), "*", (K3, "Kernel"), "=",
                          ([[4, None, None], [None, None, None], [None, None, None]], "Feature map")], title="convolution: 5x5 image, 3x3 kernel")
XIMG = [[1, 0, 0, 0, 1], [0, 1, 0, 1, 0], [0, 0, 1, 0, 0], [0, 1, 0, 1, 0], [1, 0, 0, 0, 1]]
FIGS["conv_x"] = grids([(XIMG, "Image"), "*", (K3, "Filter"), "=", ([[3, 0, 3], [0, "?", 0], [3, 0, 3]], "Feature map")], title="X image convolved with X filter")
FIGS["pool_tut"] = grids([([[29, 15, 28, 184], [0, 100, 70, 38], [12, 12, 7, 2], [12, 12, 45, 6]], "Feature map",
                           {**{(i, j): "q1" for i in (0, 1) for j in (0, 1)}, **{(i, j): "q2" for i in (0, 1) for j in (2, 3)},
                            **{(i, j): "q3" for i in (2, 3) for j in (0, 1)}, **{(i, j): "q4" for i in (2, 3) for j in (2, 3)}})], cell=44, title="4x4 feature map")
FIGS["pool_new"] = grids([([[1, 3, 2, 9], [5, 6, 1, 7], [4, 2, 0, 8], [3, 1, 6, 2]], "Feature map",
                           {**{(i, j): "q1" for i in (0, 1) for j in (0, 1)}, **{(i, j): "q2" for i in (0, 1) for j in (2, 3)},
                            **{(i, j): "q3" for i in (2, 3) for j in (0, 1)}, **{(i, j): "q4" for i in (2, 3) for j in (2, 3)}})], cell=44, title="another 4x4 feature map")
FIGS["relu_grid"] = grids([([[-3, 5, 0], [2, -1, -7], [4, -2, 6]], "Feature map before ReLU")], cell=48, title="feature map with negatives")
FIGS["conv_mock"] = grids([([[2, 0, 1, 3], [1, 1, 0, 2], [0, 2, 1, 1], [3, 0, 2, 0]], "Image", {(0, 0), (0, 1), (1, 0), (1, 1)}), "*",
                           ([[1, 0], [0, -1]], "Kernel 2x2"), "=", ([[None, None, None], [None, None, None], [None, None, None]], "Feature map (stride 1)")], title="mock convolution")
FIGS["resblock"] = flow({
    "x": (20, 85, 60, 36, "x", "box3"),
    "l1": (130, 85, 110, 36, "weight layer", "box"),
    "r1": (270, 85, 60, 36, "ReLU", "box"),
    "l2": (360, 85, 110, 36, "weight layer", "box"),
    "add": (500, 85, 46, 36, "+", "box2"),
    "out": (580, 85, 70, 36, "ReLU", "box")},
    [("x", "l1", ""), ("l1", "r1", ""), ("r1", "l2", ""), ("l2", "add", "F(x)"), ("add", "out", ""), ("x", "add", "")], w=670, h=150, title="block with a shortcut")

# ------------------------------------------------------------------ Week 10 GenAI
FIGS["gan"] = flow({
    "z": (10, 30, 120, 40, "random noise", "box3"),
    "g": (170, 30, 120, 40, "Network 1", "box"),
    "r": (170, 120, 120, 40, "real images", "box3"),
    "d": (340, 75, 120, 40, "Network 2", "box"),
    "o": (500, 75, 110, 40, "real or fake?", "box2")},
    [("z", "g", ""), ("g", "d", "fake image"), ("r", "d", ""), ("d", "o", "")], w=630, h=180, title="generative model diagram 1")
FIGS["vae"] = flow({
    "i": (10, 60, 90, 40, "input", "box3"),
    "e": (130, 60, 100, 40, "Encoder", "box"),
    "z": (260, 60, 120, 40, "latent space", "box2"),
    "d": (410, 60, 100, 40, "Decoder", "box"),
    "o": (540, 60, 90, 40, "output", "box3")},
    [("i", "e", ""), ("e", "z", ""), ("z", "d", ""), ("d", "o", "")], w=650, h=150, title="generative model diagram 2")
FIGS["diffusion"] = flow({
    "a": (10, 50, 100, 46, "clear image", "box3"),
    "b": (150, 50, 100, 46, "a little noise", "box"),
    "c": (290, 50, 100, 46, "more noise", "box"),
    "d": (430, 50, 100, 46, "pure noise", "box2")},
    [("a", "b", "+noise"), ("b", "c", "+noise"), ("c", "d", "+noise")], w=550, h=130, title="forward process")
FIGS["pipeline"] = flow({
    "a": (10, 40, 100, 44, "Tokenisation", "box"),
    "b": (130, 40, 100, 44, "Embedding", "box"),
    "c": (250, 40, 100, 44, "  ?  ", "box3"),
    "d": (370, 40, 110, 44, "Transformer\nblocks", "box"),
    "e": (500, 40, 110, 44, "Probabilities", "box"),
    "f": (630, 40, 100, 44, "Next token", "box2")},
    [("a", "b", ""), ("b", "c", ""), ("c", "d", ""), ("d", "e", ""), ("e", "f", "")], w=745, h=110, title="LLM pipeline with one step hidden")
FIGS["embed2d"] = scatter([(0.9, 0.8, True, "network"), (0.8, 0.9, True, "model"), (0.1, -0.9, False, "car"), (0.2, -0.8, False, "truck")],
                          w=340, h=300, xr=(-1, 1), yr=(-1, 1), ticks=(-1, 0, 1), xlab="dim 1", ylab="dim 2", title="2-D token embeddings")

# ------------------------------------------------------------------ Week 11 RL
FIGS["rl_v"] = rl_grid([["s1", "s2", "G"], ["s4", "s5", "s6"]], title="grid world states")
