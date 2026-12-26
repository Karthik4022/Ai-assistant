import test from 'node:test';
import assert from 'node:assert/strict';
import {group4,group2,allTopics,kuralChapters} from '../src/data/syllabus/index.js';
import {authoredLessonIds,getLesson} from '../src/data/lessons/index.js';
import {questionBank,byTopic} from '../src/data/questions/index.js';
import {makeMock,grade} from '../src/utils/quizEngine.js';
import {validateProgress} from '../src/utils/storage.js';
import {mainTasks} from '../src/data/syllabus/group2Main.js';

test('both preliminary Tamil unit distributions sum to 100',()=>{
 assert.equal(group4.reduce((a,u)=>a+u.count,0),100);
 assert.equal(group2.reduce((a,u)=>a+u.count,0),100);
 assert.equal(kuralChapters.length,20);
 assert.equal(new Set(allTopics.map(t=>t.id)).size,allTopics.length);
});
test('every indexed topic has a teaching card with five examples',()=>{
 assert.equal(authoredLessonIds.length,allTopics.length);
 for(const t of allTopics){
  const lesson=getLesson(t.id);
  assert.ok(lesson,t.id);
  assert.ok(lesson.examples.length>=5,t.id);
  for(const key of ['simple','tanglish','detail','real','trick','exam','mistake','recap','visual'])assert.ok(lesson[key],`${t.id}: ${key}`);
 }
});
test('every model question has four unique options and attribution',()=>{
 assert.equal(new Set(questionBank.map(q=>q.id)).size,questionBank.length);
 for(const q of questionBank){
  assert.equal(q.options.length,4,q.id);
  assert.equal(new Set(q.options).size,4,q.id);
  assert.ok(q.options.includes(q.answer),q.id);
  assert.ok(q.explanation,q.id);
  assert.equal(q.source,'model');
 }
});
test('every indexed topic has at least five distinct question concepts',()=>{
 for(const t of allTopics)assert.ok(new Set(byTopic(t.id).map(q=>q.conceptId)).size>=5,t.id);
});
test('100 question paper uses unique concepts and indicative unit distribution',()=>{
 const mock=makeMock(questionBank,group4,()=>.42);
 assert.equal(mock.length,100);
 assert.equal(new Set(mock.map(q=>q.id)).size,100);
 assert.equal(new Set(mock.map(q=>q.conceptId)).size,100);
 for(const u of group4)assert.equal(mock.filter(q=>q.unit===u.id).length,u.count);
});
test('grading counts correct, incorrect and unanswered',()=>{
 const qs=[{id:'a',slot:'a',unit:'grammar',answer:'அ'},{id:'b',slot:'b',unit:'writing',answer:'ஆ'},{id:'c',slot:'c',unit:'terms',answer:'இ'}];
 const result=grade(qs,{a:'அ',b:'இ'});
 assert.deepEqual([result.correct,result.incorrect,result.unanswered],[1,1,1]);
});
test('progress import rejects invalid structures and normalizes fields',()=>{
 assert.throws(()=>validateProgress(null));
 const state=validateProgress({completed:['grammar-3'],xp:4,notes:{'grammar-3':'hello'}});
 assert.equal(state.xp,4);assert.deepEqual(state.bookmarks,[]);
});
test('Group II/IIA main Tamil descriptive syllabus has seven usable tasks',()=>{
 assert.equal(mainTasks.length,7);
 for(const task of mainTasks){assert.ok(task.prompt&&task.model);assert.equal(task.examples.length,5);assert.ok(task.steps.length>=3)}
});
