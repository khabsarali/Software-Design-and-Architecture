# Task 3 · Preparing breakfast

![Breakfast activity with labeled data flowing between actions](breakfast.png)

[Editable draw.io model](breakfast.drawio) · [C++ demo and tests](main.cpp)

The kitchen has informational cohesion because it manages shared stock. A single breakfast run has **sequential cohesion** because each action needs the result of the preceding action.

| Action | Input | Output passed forward |
|---|---|---|
| Read the order | Vegetable omelette, 20 portions | Meal plan for 20 |
| Calculate demand | 20 × 0.1 kg | 2 kg required |
| Reserve ingredients | 2 kg required, 1.5 kg available | 2 kg reserved after a 0.5 kg delivery |
| Cook | Reserved vegetables and the menu | 20 prepared omelettes |
| Serve | Prepared breakfast | Meal served |

The simulation assumes immediate delivery and represents serving with console output. Run these commands from the lab folder with a C++17 compiler.

```sh
g++ -std=c++17 -Wall -Wextra -pedantic 03-activity/main.cpp -o hostel
./hostel
```

The last line should read `All checks passed.` The assertions exercise all four classes, including a second kitchen with enough stock and an invalid meal request.
