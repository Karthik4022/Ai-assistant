import {useState} from 'react';
export default function Flashcard({front,back}){const [flipped,setFlipped]=useState(false);return <button className={`flashcard ${flipped?'flipped':''}`} onClick={()=>setFlipped(!flipped)}><span className="flash-label">{flipped?'Answer':'Question'} · tap to flip</span><strong>{flipped?back:front}</strong><span className="flash-flip">↻</span></button>}
