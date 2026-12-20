<script lang="ts">
	import favicon from '#lib/assets/favicon.ico';
	import type { LayoutProps } from './$types';

	let { children }: LayoutProps = $props();
</script>

<svelte:head>
	<link rel="icon" href={favicon} />
</svelte:head>
<body>
	<div>
	<a href="/admin">Admin</a>
	<a href="/betting">Betting</a>
	<a href="/horses">Horses</a>
	<a href="/posts">Posts</a>
	<a href="/search">Search</a>
	<a href="/login">Login</a>
	</div>
</body>


{@render children()}
