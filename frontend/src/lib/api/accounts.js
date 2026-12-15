// Esempio di file API di un'area (Area 1 – account/profili).
// Ogni area crea il suo: annunci.js, ricerca.js, chat.js, notifiche.js ...
import { api } from './client.js';

/** Utente collegato, oppure null se nessuno ha fatto login. */
export async function getMe() {
	try {
		return await api.get('/accounts/me/');
	} catch {
		return null;
	}
}
