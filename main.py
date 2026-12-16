# Kitchen Perfumery — writes the entry text to /output.
import os

TEXT = """makes about 30g, one small spray bottle
top: lemon oil 1.0g, mint oil 0.3g
heart: grapefruit oil 1.0g, ginger oil 0.5g
base: cedarwood oil 0.8g, sandalwood oil 0.6g, incense oil 0.3g
perfumer's alcohol 25.5g
1. Clean glass bottle on a 0.1g scale. Weigh the base oils in first, heart next, top last. Swirl 30 seconds.
2. Pour in the alcohol, cap it, shake 20 seconds. Write today's date on the label, I'd forget otherwise.
3. Dark cupboard, 14 days. Shake it once a day the first week, then leave it alone. Cloudy at day 14? Pour it through a coffee filter into the spray bottle.
patch test first: dab a pea-sized bit on your inner arm, wait 24 hours. Itchy or red means don't wear it. Keep it off broken skin and away from flames."""

# weights check: oils 4.5g + alcohol 25.5g = 30.0g


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
