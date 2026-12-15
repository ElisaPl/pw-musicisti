// Client HTTP condiviso per parlare con le API Django.
// Custode: chi ha il "cappello" front-end base. Le singole aree NON scrivono fetch()
// sparse nei componenti: aggiungono le loro funzioni in un file dedicato
// (es. src/lib/api/annunci.js) che usa questo client.

/** Legge il cookie csrftoken impostato da Django (serve per POST/PUT/PATCH/DELETE). */
function csrfToken() {
	const match = document.cookie.match(/(?:^|;\s*)csrftoken=([^;]+)/);
	return match ? decodeURIComponent(match[1]) : '';
}

export class ApiError extends Error {
	/**
	 * @param {number} status
	 * @param {unknown} data
	 */
	constructor(status, data) {
		super(`Errore API ${status}`);
		this.status = status;
		this.data = data;
	}
}

/**
 * @param {string} method
 * @param {string} path  percorso dopo /api, es. "/accounts/me/"
 * @param {unknown} [body]
 */
async function request(method, path, body) {
	/** @type {Record<string, string>} */
	const headers = { Accept: 'application/json' };
	if (body !== undefined) headers['Content-Type'] = 'application/json';
	if (method !== 'GET') headers['X-CSRFToken'] = csrfToken();

	const res = await fetch(`/api${path}`, {
		method,
		headers,
		credentials: 'include',
		body: body === undefined ? undefined : JSON.stringify(body)
	});

	const data = res.status === 204 ? null : await res.json().catch(() => null);
	if (!res.ok) throw new ApiError(res.status, data);
	return data;
}

export const api = {
	/** @param {string} path */
	get: (path) => request('GET', path),
	/** @param {string} path @param {unknown} body */
	post: (path, body) => request('POST', path, body),
	/** @param {string} path @param {unknown} body */
	patch: (path, body) => request('PATCH', path, body),
	/** @param {string} path */
	delete: (path) => request('DELETE', path)
};
