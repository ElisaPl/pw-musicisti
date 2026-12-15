<script>
	import { page } from '$app/state';
	import { APP_NAME } from '#lib/config.js';

	const links = [
		{ href: '/cerca', label: 'Cerca' },
		{ href: '/annunci', label: 'Annunci' },
		{ href: '/chat', label: 'Chat' },
		{ href: '/notifiche', label: 'Notifiche' },
		{ href: '/profili/io', label: 'Profilo' }
	];
</script>

<header>
	<a class="logo" href="/">{APP_NAME}</a>
	<nav>
		{#each links as link (link.href)}
			<a href={link.href} aria-current={page.url.pathname.startsWith(link.href) ? 'page' : undefined}>
				{link.label}
			</a>
		{/each}
	</nav>
</header>

<style>
	header {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: space-between;
		gap: 0.5rem 1rem;
		padding: 0.75rem 1rem;
		border-bottom: 1px solid var(--bordo);
		background: var(--sfondo);
		position: sticky;
		top: 0;
	}
	.logo {
		font-weight: 700;
		font-size: 1.2rem;
		color: var(--testo);
		text-decoration: none;
	}
	nav {
		display: flex;
		flex-wrap: wrap;
		gap: 0.25rem 1rem;
	}
	nav a {
		color: var(--testo);
		text-decoration: none;
	}
	nav a[aria-current='page'] {
		color: var(--accento);
		font-weight: 600;
	}
</style>
