// Apertura di una connessione WebSocket verso Django Channels.
// Usato dall'Area 4 (chat e notifiche).

/** @param {string} path  es. "/ws/ping/" */
export function openSocket(path) {
	const proto = location.protocol === 'https:' ? 'wss' : 'ws';
	return new WebSocket(`${proto}://${location.host}${path}`);
}
