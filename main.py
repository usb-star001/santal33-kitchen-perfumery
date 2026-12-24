import os

# Beginner Santal 33-inspired recipe: 100.0g batch, 21-day cure.
ENTRY = "100.0g Kitchen Santal: 5.5g sandalwood, 0.9g leather, 21-day cure (inspired-by)\nCreamy sandalwood, powdery iris, dry leather. Cosmetic oils/accords; 0.1g scale. Ambroxan 10% stock = 1.0g crystals + 9.0g alcohol.\nBase: sandalwood oil 5.5g, cedarwood 1.8g, ambroxan 10% stock 4.0g, leather accord 0.9g, papyrus accord 0.8g.\nHeart: iris accord 1.8g, violet accord 0.9g. Top: cardamom oil 0.3g.\n16.0g scent materials (12.4g neat) + perfumer's alcohol 96% 84.0g = 100.0g.\n1) Gloves on; tare a dark bottle; weigh base, heart, top, swirling after each; rest 24h.\n2) Add alcohol in 3 pours, swirling; cap with headspace, label/date.\n3) Macerate cool/dark 21 days: roll daily week 1, then weekly; test on paper. Cloudy? Rest 48h, filter, rest 2 days. Harsh leather? +1 week.\nSafety: patch-test 1 spray inside the elbow, wait 24h; stop if red/itchy/burning. Avoid eyes/broken skin; flammable, keep from heat/children. Obey supplier IFRA maxima; if lower, cut that material, top up alcohol to 100.0g."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
