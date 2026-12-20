<!-- src/routes/items/+page.svelte -->
<p>halo</p>
<script lang="ts">
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<h1>Home</h1>
<a href="/posts">Posztok</a>