<!-- src/routes/items/+page.svelte -->
<p>halo</p>
<script lang="ts">
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<h1>Lovak</h1>
<ul>
	{#each data.items as item}
		<li><a href="/horses/{item.id}">{item.horse_name}</a></li>
	{/each}
</ul>