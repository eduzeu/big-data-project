export default async function build({presentation,input}) {
  if(input.reset) presentation.slides.delete(presentation.slides.items.map(s=>s.id));
  function text(slide,value,top,size=24,height=125,bold=false){
    const box=slide.shapes.add({geometry:'textbox',position:{left:72,top,width:1120,height},fill:'none',line:{fill:'none',width:0}});
    box.text=value;box.text.style={fontFamily:'Arial',fontSize:size+'pt',bold,color:'#000000'};
    return box;
  }
  for(const data of input.slides){
    const slide=presentation.slides.add({width:1280,height:720});slide.background.fill='#FFFFFF';
    text(slide,data.title,data.cover?115:50,data.cover?42:32,data.cover?200:100,true);
    for(const b of data.body||[])text(slide,b.text,b.top,b.size||24,b.height||125);
    if(data.table){
      const values=data.table.values;
      const table=slide.tables.add({rows:values.length,columns:values[0].length,left:72,top:data.table.top||190,width:1120,height:data.table.height||280,values});
      for(let r=0;r<values.length;r++)for(let c=0;c<values[0].length;c++){
        const cell=table.getCell(r,c);cell.fill=r===0?'#EEEEEE':'#FFFFFF';
        cell.text.style={fontFamily:'Arial',fontSize:'22pt',bold:r===0,color:'#000000'};
      }
    }
    slide.speakerNotes.text=data.notes;
  }
  return {slides:presentation.slides.items.length};
}
