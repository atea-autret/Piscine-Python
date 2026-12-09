from os import get_terminal_size

# PERSONNAL DOCUMENTATION
# In python enumerate is use to read an iterable object (list, tuple, str...)
# enumerate(iterable, start=0), start fix the start number of the compteur
# If needed we have to instal "pip install tqdm" on the evaluator's cumputer

# FORMAT
# 100%|[=====================>          ]| 333/333
# └─┬─┘└──────────────┬──────────────┘└────┬────┘
# texte              bar                 texte


def ft_tqdm(lst: range) -> None:
    """Display a progress bar while iterating over lst"""
    total = len(lst)
    try:
        width = get_terminal_size().columns
    # if the result is redirected we use 80 (a file have no width)
    except OSError:
        width = 80
    text_len = len(f"100%|[]| {total}/{total}") + 1  # the line without the bar
    bar_width = width - text_len
    for i, elem in enumerate(lst, start=1):
        progress = i / total
        # int() because a string can't be repeated a float number of times
        filled = int(progress * bar_width)
        bar_to_print = "█" * filled + " " * (bar_width - filled)
        # \r goes back to the start of the line to overwrite the old bar
        print(f"\r{int(progress * 100):3}%|{bar_to_print}| {i}/{total}",
              end="", flush=True)
        yield elem
