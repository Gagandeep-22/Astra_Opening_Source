// Run node pack.cjs path/to/motion after rendering frames 1-54 from Blender.
const {createCanvas,loadImage}=require('@napi-rs/canvas')
const fs=require('node:fs'), path=require('node:path')
async function pack(){
 const dir=process.argv[2]||'motion'
 fs.mkdirSync('reveal',{recursive:true})
 for(let sheet=0;sheet<6;sheet++){
  const canvas=createCanvas(1536,1536),ctx=canvas.getContext('2d')
  for(let j=0;j<9;j++){
   const name=String(sheet*9+j+1).padStart(4,'0')+'.png'
   const img=await loadImage(path.join(dir,name))
   ctx.drawImage(img,j%3*512,Math.floor(j/3)*512,512,512)
  }
  fs.writeFileSync('reveal/pose'+sheet+'.webp',canvas.toBuffer('image/webp',88))
 }
}
pack().catch(e=>{console.error(e);process.exitCode=1})
