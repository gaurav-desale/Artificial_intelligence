########## chatbot program :
import random

responses = {
    "hello": ["Hi there!", "Hello!", "Hey!"],
    "how are you": ["I'm good, thanks!", "I'm just a chatbot, but I'm here to help."],
    "bye": ["Goodbye!", "See you later!", "Farewell!"]
}

print("Type 'exit' to quit")

while True:
    user_input = input("You: ").lower()

    if user_input == "exit":
        print("Chatbot: Goodbye!")
        break

    reply = "I don't understand that. Please ask another question."
    for key in responses:
        if key in user_input:
            reply = random.choice(responses[key])
            break

    print("Chatbot:", reply)




########## missionary cannibals :
from collections import deque

def solve_missionaries_cannibals():
    start = (3, 3, 1)
    goal = (0, 0, 0)

    queue = deque([(start, [])])
    visited = set([start])

    moves = [(1,0), (2,0), (0,1), (0,2), (1,1)]

    while queue:
        (m, c, b), path = queue.popleft()

        if (m, c, b) == goal:
            return path + [(m, c, b)]

        for dm, dc in moves:
            if b == 1:
                nm, nc, nb = m - dm, c - dc, 0
            else:
                nm, nc, nb = m + dm, c + dc, 1

            if nm < 0 or nc < 0 or nm > 3 or nc > 3:
                continue

            if (nm > 0 and nm < nc) or (3 - nm > 0 and 3 - nm < 3 - nc):
                continue

            if (nm, nc, nb) not in visited:
                visited.add((nm, nc, nb))
                queue.append(((nm, nc, nb), path + [(m, c, b)]))

    return None

solution = solve_missionaries_cannibals()
if solution:
    print("Solution:")
    for step in solution:
        print(step)
else:
    print("No solution found")






######## Tic-Tac-Toe:
import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe")

current_player = "X"
moves = 0

buttons = [[None]*3 for _ in range(3)]

def check_winner(p):
    for i in range(3):
        if all(buttons[i][j]["text"] == p for j in range(3)):
            return True
        if all(buttons[j][i]["text"] == p for j in range(3)):
            return True
    if all(buttons[i][i]["text"] == p for i in range(3)):
        return True
    if all(buttons[i][2-i]["text"] == p for i in range(3)):
        return True
    return False

def button_click(r, c):
    global current_player, moves
    if buttons[r][c]["text"] == "":
        buttons[r][c]["text"] = current_player
        moves += 1

        if check_winner(current_player):
            messagebox.showinfo("Game Over", f"Player {current_player} wins!")
            root.quit()
        elif moves == 9:
            messagebox.showinfo("Game Over", "It's a draw!")
            root.quit()
        else:
            current_player = "O" if current_player == "X" else "X"

for r in range(3):
    for c in range(3):
        buttons[r][c] = tk.Button(root, text="", width=6, height=2,
                                  font=("Helvetica", 24),
                                  command=lambda r=r, c=c: button_click(r,c))
        buttons[r][c].grid(row=r, column=c)

root.mainloop()





####### tower of hanoi :
def tower_of_hanoi(n, source, destination, auxiliary):
    if n == 1:
        print(f"Move disk 1 from {source} to {destination}")
        return

    tower_of_hanoi(n-1, source, auxiliary, destination)
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n-1, auxiliary, destination, source)

tower_of_hanoi(3, 'A', 'C', 'B')





######## Water Jug Problem :
from collections import deque

def water_jug_problem(x_capacity, y_capacity, target):
    visited = set()
    queue = deque([(0, 0, [])])

    while queue:
        x, y, path = queue.popleft()

        if x == target or y == target:
            return path + [(x, y)]

        if (x, y) in visited:
            continue
        visited.add((x, y))

        states = [
            (x_capacity, y),
            (x, y_capacity),
            (0, y),
            (x, 0),
            (x - min(x, y_capacity - y), y + min(x, y_capacity - y)),
            (x + min(y, x_capacity - x), y - min(y, x_capacity - x))
        ]

        for s in states:
            queue.append((s[0], s[1], path + [(x, y)]))

    return "No solution found"

print(water_jug_problem(4, 3, 2))





########  DFS :

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def preorder(node):
    if node:
        print(node.value, end=" ")
        preorder(node.left)
        preorder(node.right)

def inorder(node):
    if node:
        inorder(node.left)
        print(node.value, end=" ")
        inorder(node.right)

def postorder(node):
    if node:
        postorder(node.left)
        postorder(node.right)
        print(node.value, end=" ")

A = TreeNode('A')
B = TreeNode('B')
C = TreeNode('C')
D = TreeNode('D')
E = TreeNode('E')
F = TreeNode('F')

A.left = B
A.right = C
B.left = D
B.right = E
C.right = F

print("Preorder:")
preorder(A)
print("\nInorder:")
inorder(A)
print("\nPostorder:")
postorder(A)




######## BFS :
from collections import deque

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def bfs(root):
    if not root:
        return

    queue = deque([root])
    while queue:
        node = queue.popleft()
        print(node.value, end=" ")

        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

A = TreeNode('A')
B = TreeNode('B')
C = TreeNode('C')
D = TreeNode('D')
E = TreeNode('E')
F = TreeNode('F')

A.left = B
A.right = C
B.left = D
B.right = E
C.right = F

print("BFS Traversal:")
bfs(A)





######## Traveling Salesman Problem :
import itertools

cities = [
    [0,29,20,21],
    [29,0,15,18],
    [20,15,0,25],
    [21,18,25,0]
]

n = len(cities)
best = 9999

for p in itertools.permutations(range(n)):
    d = 0
    for i in range(n-1):
        d += cities[p[i]][p[i+1]]
    d += cities[p[-1]][p[0]]

    if d < best:
        best = d
        path = p
print("best path",path)
print("best smallest distance", best)