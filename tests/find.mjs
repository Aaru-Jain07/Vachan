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
console.log('find: 6 checks ok');
