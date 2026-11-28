export function draw(target, data, {node, mark, choose}) {
  const wall = node('div','','machine-board');
  for (const name of Object.keys(data.cohorts.current_by_region)) {
    const assets = data.decisions.filter(row=>row.region===name && row.estimate!==null).slice(0,4);
    if (!assets.length) continue;
    const shop=node('section','','machine-group');
    shop.append(node('h3',name));
    for (const machine of assets) {
      const unit=node('button','','viz-button'); unit.type='button'; unit.dataset.key=machine.key;
      unit.dataset.alert=String(machine.status==='manual' || machine.status==='booked');
      unit.setAttribute('aria-label',`${machine.key} ${machine.action} ${mark(machine.estimate)}`);
      unit.append(node('strong',machine.pool),node('small',mark(machine.estimate)));
      unit.onclick=()=>choose(machine.key);
      shop.append(unit);
    }
    wall.append(shop);
  }
  target.replaceChildren(wall,node('p','每店组显示待办优先靠前的设备，标深底的停单需要复测或人工核实。','chart-caption'));
}
