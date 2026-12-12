# Agentic engineering intro: presentation build commands

# Build the HTML deck, the same file GitHub Pages serves
html:
    npx @marp-team/marp-cli@4.4.0 slides.md -o index.html --html --no-stdin

# Start a local preview server on this folder
serve:
    npx @marp-team/marp-cli@4.4.0 -I . --html --server

# Render every slide as a PNG at double scale
pngs:
    mkdir -p slides-png
    npx @marp-team/marp-cli@4.4.0 slides.md --html --images png --image-scale 2 --allow-local-files -o slides-png/slides.png

# Render each assets/diagrams/*.d2 file to SVG through Kroki
diagrams:
    for f in assets/diagrams/*.d2; do [ -e "$f" ] || continue; curl -sS --fail -H 'Content-Type: text/plain' --data-binary @"$f" "${KROKI_URL:?set KROKI_URL}/d2/svg" -o "${f%.d2}.svg"; done

# Rebuild the Agentic Factory slide and its bubble animation in slides.md
factory:
    uv run python tools/factory-slide.py

# Run the deck check; pass --strict to fail on an empty name list
check *ARGS:
    uv run python scripts/check-deck.py {{ARGS}}

# Run the check script fixture tests with an 80 percent coverage floor
test:
    uv run --with pytest --with pytest-cov pytest tests/test_check_deck.py --cov=scripts --cov-report=term-missing --cov-fail-under=80

# Check, render PNGs, then build the HTML; stops at the first failure
verify: check pngs html

# Build the deck and open it in the default browser
open: html
    open index.html

# Remove build outputs
clean:
    rm -f index.html
    rm -rf slides-png/

# Build index.html, commit it with any new asset, and push to GitHub Pages
publish:
    bash scripts/publish.sh
