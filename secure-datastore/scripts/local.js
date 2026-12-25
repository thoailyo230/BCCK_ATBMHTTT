const hre=require('hardhat');
async function deploy(secure){if(hre.network.name!=='hardhat'||(await hre.ethers.provider.getNetwork()).chainId!==31337n)throw Error('Local in-process chain only'); const c=await (await hre.ethers.getContractFactory('Datastore')).deploy(secure);await c.waitForDeployment();return c;}
module.exports={deploy};
