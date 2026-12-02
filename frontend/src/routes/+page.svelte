<!-- src/routes/items/+page.svelte -->
<p>halo</p>
<script lang="ts">
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>

<h1>Items</h1>
<ul>
	{#each data.items as item}
		<div>
			<h3>{item.title}</h3>
			<p>{item.body}</p>
		</div>
	{/each}
</ul>