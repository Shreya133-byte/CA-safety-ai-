# CA Safety AI

A mobile-first preventive personal safety platform prototype built as a frontend demo with simulated AI logic.

## Files

- `index.html` — Main frontend prototype with five screens and clickable navigation.
- `script.css` — Modern mobile-first styling with a soft blue, purple, and red accent palette.
- `AI.py` — Python mock AI module with simulated risk scoring, route recommendations, and nearby safety data.

## AI integration

The project currently includes:

- frontend AI simulation in `index.html` using JavaScript
- backend-style mock logic in `AI.py` for future integration

If you want to keep this as a frontend-only deploy, you can still use the JavaScript simulation and keep `AI.py` as a reference for later backend work.

## Deployment

### Frontend-only deploy options

- **GitHub Pages**
- **Netlify**
- **Vercel**
- **Cloudflare Pages**

These hosts support static HTML/CSS deployments directly from the repository.

### Keeping AI integration

If you want to preserve the AI prototype without a real backend:

- keep `AI.py` in the repo as a simulation module
- continue using the frontend JS logic for demo interactions
- optionally add a backend later to serve AI predictions from `AI.py`

## Running locally

Just open `index.html` in a browser to use the prototype.

If you want to run the Python mock AI file:

```powershell
python AI.py
```

That prints a sample simulated safety analysis output.
