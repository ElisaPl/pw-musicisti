<!-- Home – Area 3 (ricerca + home). Per ora mostra solo lo stato del back-end. -->
<script>
	import { onMount } from 'svelte';
	import { api } from '#lib/api/client.js';
	import { openSocket } from '#lib/api/ws.js';
	import { APP_NAME, APP_TAGLINE } from '#lib/config.js';

	let apiStato = $state('controllo…');
	let wsStato = $state('controllo…');

	onMount(() => {
		api
			.get('/health/')
			.then((d) => (apiStato = `ok (${d.app})`))
			.catch(() => (apiStato = 'non raggiungibile'));

		const ws = openSocket('/ws/ping/');
		ws.onmessage = (e) => (wsStato = `ok – ${JSON.parse(e.data).message}`);
		ws.onerror = () => (wsStato = 'non raggiungibile');
		return () => ws.close();
	});
</script>

<h1>{APP_NAME}</h1>
<p>{APP_TAGLINE}</p>

<h2>Stato dello scheletro</h2>
<ul>
	<li>API Django: <strong>{apiStato}</strong></li>
	<li>WebSocket (Channels): <strong>{wsStato}</strong></li>
	<li>Documentazione API: <a href="/api/docs/">/api/docs/</a></li>
</ul>
