<!-- Riquadro temporaneo per le pagine non ancora sviluppate. Da eliminare a fine progetto. -->
<script>
	/** @type {{ titolo: string, area: string, mockup?: string }} */
	let { titolo, area, mockup = '' } = $props();
</script>

<section>
	<h1>{titolo}</h1>
	<p>Pagina da sviluppare – <strong>{area}</strong>{#if mockup}&nbsp;· mockup: {mockup}{/if}</p>
</section>

<style>
	section {
		border: 2px dashed var(--bordo);
		border-radius: 12px;
		padding: 2rem;
		text-align: center;
		color: var(--testo-tenue);
	}
	h1 {
		color: var(--testo);
		margin-top: 0;
	}
</style>
