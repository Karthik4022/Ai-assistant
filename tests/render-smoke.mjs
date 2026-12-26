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
 }
 console.log(`SSR render smoke: ${routes.length} routes passed`);
}finally{await server.close()}
