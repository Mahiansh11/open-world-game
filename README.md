# Open-World Adventure 🎮

A 2D open-world exploration game built with **Python + Pygame**.

Features an infinite-feeling procedurally generated world with lakes,
beaches, forests, rocks, collectible items, friendly NPCs with dialogue,
and a full day/night cycle.

## ✨ Features
- 🗺️ Procedural terrain generation (grass, water, sand, forest, rocks)
- 🚶 Smooth WASD / arrow-key movement with collision detection
- 💎 Collectibles: coins, gems, potions & herbs
- 🧑‍🤝‍🧑 12 NPCs with randomized dialogue (press **E** to talk)
- 🌗 Day/night cycle with dynamic screen tinting
- 🌲 Decorative trees that block movement

## 🕹️ Controls
| Key | Action |
|-----|--------|
| WASD / Arrows | Move |
| E | Talk to nearby NPC |
| ESC | Quit |

## 🚀 Getting Started
```bash
pip install -r requirements.txt
python main.py
```

## 📁 Project Structure
```
open-world-game/
├── main.py        # Game loop & orchestration
├── world.py       # Procedural terrain, items & trees
├── player.py      # Player movement + camera + collision
├── npcs.py        # NPC spawning & dialogue
├── ui.py          # HUD, prompts & dialogue box
├── requirements.txt
└── README.md
```

## 🛠️ Tech
- Python 3.9+
- Pygame 2.x

---
Made with ❤️ and Pygame.
