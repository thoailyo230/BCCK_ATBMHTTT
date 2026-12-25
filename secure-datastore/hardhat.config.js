require('@nomicfoundation/hardhat-ethers');
require('solidity-coverage');
const {subtask}=require('hardhat/config');
const {TASK_COMPILE_SOLIDITY_GET_SOLC_BUILD}=require('hardhat/builtin-tasks/task-names');
subtask(TASK_COMPILE_SOLIDITY_GET_SOLC_BUILD).setAction(async ({solcVersion},hre,runSuper)=>solcVersion==='0.8.24'?{compilerPath:require.resolve('solc/soljson.js'),isSolcJs:true,version:solcVersion,longVersion:require('solc').version()}:runSuper());
module.exports={solidity:{version:'0.8.24',settings:{optimizer:{enabled:true,runs:200},evmVersion:'shanghai'}},networks:{hardhat:{chainId:31337,hardfork:'shanghai'}}};
