import {allTopics} from '../data/syllabus/index.js';
import {authoredLessonIds} from '../data/lessons/index.js';
export const completionPercent=completed=>Math.round(100*completed.length/Math.max(1,authoredLessonIds.length));
export const contentCoverage=()=>({syllabus:allTopics.length,lessons:authoredLessonIds.length,missing:allTopics.length-authoredLessonIds.length});
export const weakUnits=history=>{const rows={};history.forEach(h=>(h.results||[]).forEach(r=>{const x=rows[r.unit]||{correct:0,total:0};x.total++;if(r.isCorrect)x.correct++;rows[r.unit]=x}));return Object.entries(rows).map(([unit,v])=>({unit,...v,percent:Math.round(v.correct/v.total*100)})).sort((a,b)=>a.percent-b.percent)};
