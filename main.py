"""Entry point for platforms that expect main.py.

Some PaaS (including Bothost in "Python" mode) can default to running:
    python main.py
So we forward to the existing bot.py main().
"""

from bot import main

if __name__ == "__main__":
    main()
