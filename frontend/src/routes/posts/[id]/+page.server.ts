import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';

export interface Post{
    id:Number;
    title:string;
    body:string;
}
export const load: PageServerLoad = async ({ fetch, params }) => {
    const res = await fetch(`http://127.0.0.1:5000/api/posts/${params.id}`);

    if (!res.ok) {
        throw error(res.status, 'Failed to load items from Flask API');
    }

    return {post: await res.json()};
};