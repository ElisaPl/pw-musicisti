<script>
	import { getAnnunci } from '#lib/api/annunci.js';

	const promessa = getAnnunci();
	const etichetteProgetto = {
		stable: 'Progetto stabile',
		collaboration: 'Collaborazione/turnista',
		event: 'Evento',
		other: 'Altro'
	};
</script>

<h1>Annunci</h1>

{#await promessa}
	<p>Caricamento…</p>
{:then annunci}
	{#if annunci.length === 0}
		<p>Ancora nessun annuncio.</p>
	{:else}
		<ul>
			{#each annunci as annuncio (annuncio.id)}
				<li>
					<h2>{annuncio.title}</h2><h5><strong>Pubblicato da:</strong> {annuncio.profile_name}</h5>
					<p>{annuncio.description}</p>
					<p>
						<strong>Tipo:</strong> {etichetteProgetto[annuncio.project_type] ?? annuncio.project_type}
						{#if annuncio.looking_for_instrument_names.length > 0}
							· <strong>Cerco:</strong> {annuncio.looking_for_instrument_names.join(', ')}
						{/if}
						{#if annuncio.location}
							· <strong>Zona:</strong> {annuncio.location}
						{/if}

						
					</p>
				</li>
				<hr>
			{/each}
		</ul>
	{/if}
{:catch}
	<p>Non riesco a caricare gli annunci.</p>
{/await}