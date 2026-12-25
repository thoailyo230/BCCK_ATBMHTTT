const fs = require('node:fs');
const path = require('node:path');
const { createHash, randomBytes } = require('node:crypto');
const { add, cat, ipfs } = require('./privacy');

async function main() {
  if (process.env.DEDICATED_IPFS_LAB !== 'YES' || !process.env.IPFS_PATH) {
    throw new Error('Set IPFS_PATH to a new dedicated offline repo and DEDICATED_IPFS_LAB=YES');
  }
  const repo = path.resolve(process.env.IPFS_PATH);
  if (path.basename(repo) !== 'ipfs-delete-lab') throw new Error('Use only ipfs-delete-lab');
  const stat = await (await ipfs('repo/stat')).json();
  if (!stat.RepoPath || path.resolve(stat.RepoPath) !== repo) throw new Error('IPFS API does not match the dedicated repo');

  const payload = Buffer.concat([
    Buffer.from('synthetic-ipfs-delete-test:'),
    randomBytes(32),
  ]);
  const sha256 = createHash('sha256').update(payload).digest('hex');
  const cid = await add(payload);
  const before = await cat(cid);
  if (!before.equals(payload)) throw new Error('Round-trip mismatch before deletion');

  const pinResponse = await ipfs('pin/rm', { arg: cid });
  await pinResponse.text();

  const gcResponse = await ipfs('repo/gc');
  const gcLog = await gcResponse.text();

  let readableAfterGc = true;
  let readError = null;
  try {
    await cat(cid);
  } catch (error) {
    if (!/block was not found|could not find|no link named|not found locally/i.test(error.message)) throw error;
    readableAfterGc = false;
    readError = error.message;
  }

  const result = {
    tested_at_utc: new Date().toISOString(),
    scope: 'isolated local offline IPFS repo',
    cid,
    payload_sha256: sha256,
    readable_before_unpin: true,
    unpinned: true,
    repo_gc_completed: true,
    readable_after_gc: readableAfterGc,
    expected_local_deletion_confirmed: !readableAfterGc,
    read_error_after_gc: readError,
    limitation: 'This confirms removal only from this isolated local repo. It does not prove global erasure or deletion from other peers or copies.',
    gc_log: gcLog.trim().split(/\r?\n/).filter(Boolean),
  };

  fs.mkdirSync('results', { recursive: true });
  fs.writeFileSync('results/ipfs_delete_test.json', `${JSON.stringify(result, null, 2)}\n`);
  console.log(JSON.stringify(result, null, 2));

  if (readableAfterGc) throw new Error('CID remained readable after unpin and repo GC');
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
