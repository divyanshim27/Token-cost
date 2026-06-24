# token-cost

One command to answer "how many tokens is this, and what would it cost me
across GPT, Claude, and Gemini?" — instead of opening seven pricing pages.

## Usage

```bash
pip install tiktoken   # optional, for accurate counts — falls back to a
                        # chars/4 estimate if you skip this

python token_cost.py "your prompt here"
python token_cost.py -f prompt.txt
cat prompt.txt | python token_cost.py
python token_cost.py "..." --output-ratio 1.0   # assume reply ≈ prompt length
```

## Example output

```
input tokens (approx): 1,204
assumed output tokens: 602  (--output-ratio 0.5)

model                  input $  output $   total $
gpt-4o                 0.00301   0.00602   0.00903
gpt-4o-mini            0.00018   0.00036   0.00054
claude-opus-4.7        0.01806   0.04515   0.06321
claude-sonnet-4.6      0.00361   0.00903   0.01264
claude-haiku-4.5       0.00096   0.00241   0.00337
gemini-2.5-pro         0.00151   0.00602   0.00753
gemini-2.5-flash       0.00009   0.00018   0.00027
```

## A note on the pricing table

Prices live in a plain dict at the top of `token_cost.py` and are dated.
Provider pricing changes often — check it against current pricing pages
before using this for anything beyond a ballpark, and feel free to send a
PR updating the numbers.

## License

MIT