const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');

const onclickMatches = html.match(/onclick=["']([^"']+)["']/g) || [];
const uniqueOnclicks = [...new Set(onclickMatches)];
console.log('Unique onclick attributes found in HTML:');
uniqueOnclicks.forEach(o => console.log('  ', o));

const methods = [
  'switchView',
  'openExcelModal',
  'toggleAudio',
  'openStatsModal',
  'takeScreenshot',
  'resetCamera',
  'togglePause',
  'treeViewZoomFit',
  'treeViewExpandAll',
  'treeViewCollapseAll',
  'openDrawer',
  'openDrawerById',
  'closeDrawer',
  'closeExcelModal',
  'closeStatsModal'
];

console.log('\nChecking SolarApp methods implementation:');
let missing = 0;
methods.forEach(m => {
  const exists = html.includes(m + '(') || html.includes(m + ' =') || html.includes(m + ' (');
  console.log(`  ${m}: ${exists ? 'EXISTS' : 'MISSING'}`);
  if (!exists) missing++;
});

if (missing === 0) {
  console.log('\nSUCCESS: All handlers and methods exist!');
} else {
  console.error('\nFAILURE: ' + missing + ' methods missing!');
}
