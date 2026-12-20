import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';

export interface Horse{
	id:Number;
	horse_name:string;
	breed:string;
}
export const load: PageServerLoad = async ({ fetch }) => {
	const res = await fetch('http://127.0.0.1:5000/api/horses');

	if (!res.ok) {
		throw error(res.status, 'Failed to load items from Flask API');
	}

	const items: Horse[] = await res.json();
	return { items };
};