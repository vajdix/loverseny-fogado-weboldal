// src/routes/items/+page.server.ts
import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';

export interface Post{
	id:Number;
	title:string;
	body:string;
}
export const load: PageServerLoad = async ({ fetch }) => {
	const res = await fetch('http://127.0.0.1:5000/api/posts');

	if (!res.ok) {
		throw error(res.status, 'Failed to load items from Flask API');
	}

	const items: Post[] = await res.json();
	return { items };
};