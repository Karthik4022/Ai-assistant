export function shuffle(items,rng=Math.random){const out=[...items];for(let i=out.length-1;i>0;i--){const j=Math.floor(rng()*(i+1));[out[i],out[j]]=[out[j],out[i]]}return out}
export function makeMock(bank,units,rng=Math.random){return units.flatMap(unit=>{
 const pool=shuffle(bank.filter(q=>q.unit===unit.id),rng);
 if(!pool.length)throw Error(`No questions for ${unit.id}`);
 const concepts=new Set();
 const distinct=pool.filter(q=>{const key=q.conceptId||q.id;if(concepts.has(key))return false;concepts.add(key);return true});
 const selected=distinct.length>=unit.count?distinct:pool;
 return Array.from({length:unit.count},(_,i)=>({...selected[i%selected.length],slot:`${unit.id}-${i}`}));
})}
export function grade(questions,answers){const results=questions.map(q=>({...q,selected:answers[q.slot||q.id]||null,isCorrect:answers[q.slot||q.id]===q.answer}));return {correct:results.filter(q=>q.isCorrect).length,incorrect:results.filter(q=>q.selected&&!q.isCorrect).length,unanswered:results.filter(q=>!q.selected).length,results}}
