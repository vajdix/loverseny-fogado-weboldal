<script lang="ts">
    import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();
</script>


<h1>{data.horse[0]?.horse_name}</h1>
<p>{@html data.horse[0]?.breed}</p>