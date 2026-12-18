// Funzioni API dell'Area 2 – annunci.
import { api } from './client.js';

/** Elenco degli annunci attivi. */
export async function getAnnunci() {
	const dati = await api.get('/ads/');
	return Array.isArray(dati) ? dati : dati.results;
}