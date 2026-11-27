export const ITALIAN_ONLY: boolean;
export const italianGames: Readonly<Record<string,{number:number|string;name:string;entry?:string;revision?:string;cover?:string;coverRevision?:string}>>;
export function isItalianReview(id:string,search:string):boolean;
export function localizedReviewSource(id:string,source:string,search:string):string;
export function localizedReviewCover(id:string,search:string):string|undefined;
