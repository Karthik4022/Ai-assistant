import React from 'react';
import {renderToString} from 'react-dom/server';
import {createServer} from 'vite';

globalThis.localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
const server=await createServer({server:{middlewareMode:true},appType:'custom'});
try{
 const {default:App}=await server.ssrLoadModule('/src/App.jsx');
 const routes=['dashboard','group4','group2','group2main','lessons','unit/grammar','topic/grammar-3','topic/literature-51','memory','questions','practice','previous','mock','daily','flashcards','games','mindmaps','revision','bookmarks','notes','analytics','weak'];
 for(const route of routes){
  globalThis.location={hash:`#${route}`};
  const html=renderToString(React.createElement(App));
  if(!html.includes('main-area'))throw Error(`Missing content on ${route}`);
  if(route==='dashboard'&&(!html.includes('Learn Tamil.')||!html.includes('Group 4 Syllabus')))throw Error('English dashboard/navigation missing');
  if(route==='topic/grammar-3'&&(!html.includes('Explain Simply')||!html.includes('குறில்')))throw Error('Bilingual topic lesson missing');
  if(route==='previous'&&(!html.includes('Open official paper')||!html.includes('Open final key')))throw Error('Official paper/key links missing');
 }
 console.log(`SSR render smoke: ${routes.length} routes passed`);
}finally{await server.close()}
