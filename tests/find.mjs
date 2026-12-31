// What people type to find their building, and what should come first.
import { split, near, search } from '../web/js/find.js';
import assert from 'assert/strict';
assert.deepEqual([split('mangalam CHS,Upper Govind Nagar').name, split('mangalam CHS,Upper Govind Nagar').area], ['Mangalam CHS', 'Upper Govind Nagar']);
assert.equal(split('Sai Krupa society Sanpada').area, 'Sanpada');
assert.equal(split('shanti aptmts, kothrud').core, 'shanti');
assert.equal(split('Pritam Sadan').area, '');
assert.ok(near('mangalm', 'mangalam') && near('nager', 'nagar') && !near('abc', 'abd'));
const map = { 'mangalam Upper Govind Nagar': [], 'Upper Govind Nagar': [{ k: 'a', name: 'Govind Nagar', sub: 'Andaman', g: 'Andaman and Nicobar Islands' }, { k: 'a', name: 'Upper Govind Nagar', sub: 'Malad East', g: 'Mumbai, Maharashtra' }], mangalam: [{ k: 'b', name: 'Mangalam', sub: 'Kochi', g: 'Kerala' }] };
const r = await search('mangalam CHS,Upper Govind Nagar', async q => map[q] || []);
assert.equal(r.list[0].name, 'Upper Govind Nagar');            // the area typed beats a namesake in another state
// with the suburb typed too, the Govind Nagar in Malad wins, and a school whose name only shares "Upper" is not offered as the area
const map2 = { 'govind nagar malad': [{ k: 'a', name: 'Govind Nagar', sub: 'Malad East, P/N Ward', g: 'Mumbai, Maharashtra' }], 
  'Upper Govind Nagar, Malad': [{ k: 'p', name: 'Government Upper Primary School', sub: 'Santhi Nagar', g: 'Kerala' }], mangalam: [{ k: 'a', name: 'Mangalam', sub: 'Villianur Taluk', g: 'Puducherry' }],
  Malad: [{ k: 'a', name: 'Malad East', sub: 'P/N Ward', g: 'Mumbai, Maharashtra' }], 'Upper Govind Nagar': [{ k: 'a', name: 'Govind Nagar', sub: 'South Andaman', g: 'Andaman and Nicobar Islands' }, { k: 'a', name: 'Govind Nagar', sub: 'R/C Ward', g: 'Mumbai, Maharashtra' }] };
const r2 = await search('mangalam CHS,Upper Govind Nagar, Malad', async q => map2[q] || []);
assert.equal(r2.list[0].sub, 'Malad East, P/N Ward');
assert.ok(r2.list.find(x => x.name === 'Malad East').am >= .5 && r2.list.find(x => x.sub === 'R/C Ward').am < .5);   // the suburb is offered; a Govind Nagar elsewhere in Mumbai is not
assert.ok(r2.list.filter(x => x.am >= .5).every(x => !/School|Puducherry/.test(x.name + x.g)));
console.log('find: 9 checks ok');
