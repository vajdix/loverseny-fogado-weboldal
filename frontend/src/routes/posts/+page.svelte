<!-- src/routes/items/+page.svelte -->
<p>halo</p>
<script lang="ts">
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<h1>Posztok</h1>
<ul>
	{#each data.items as item}
		<li><a href="/posts/{item.id}">{item.title}</a></li>
	{/each}
</ul>