import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vite';

// In sviluppo il front-end gira su :5173 e il back-end su :8000.
// Il proxy inoltra /api e /ws al back-end: così il browser vede un solo indirizzo
// e non servono configurazioni CORS particolari.
// In Docker BACKEND_URL vale http://backend:8000 (vedi docker-compose.yml).
const backend = process.env.BACKEND_URL ?? 'http://localhost:8000';

export default defineConfig({
	plugins: [
		sveltekit({
			compilerOptions: {
				// Svelte 5 in modalità "runes" ($state, $props, ...)
				runes: ({ filename }) =>
					filename.split(/[/\\]/).includes('node_modules') ? undefined : true
			},
			// SPA statica: il build produce file HTML/JS/CSS serviti da qualunque web server.
			adapter: adapter({ fallback: 'index.html' })
		})
	],
	server: {
		host: true,
		port: 5173,
		proxy: {
			'/api': backend,
			'/admin': backend,
			'/static': backend,
			'/ws': { target: backend.replace(/^http/, 'ws'), ws: true }
		}
	}
});
