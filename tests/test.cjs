const assert=require('node:assert/strict'),d=require('../workflows/Demo.json').nodes,w=require('../workflows/Avancado.json').nodes
const run=(n,rows)=>Function('$input',n.parameters.jsCode)({all:()=>rows})
const data=run(d[1]),rows=run(d[2],data)
assert.deepEqual(rows,run(w[3],data))
assert.deepEqual(rows.map(r=>r.json.status),["Estável", "Atenção", "Crítico", "Sem dados"])
const validate=output=>Function('$input','$',w[5].parameters.jsCode)({first:()=>({json:{output}})},()=>({first:()=>rows[0]}))[0].json.resultado
assert.ok(validate('abc').erro)
assert.equal(validate(JSON.stringify({parecer:'ok',status:'inventado'})).status,rows[0].json.status)
console.log('OK')
