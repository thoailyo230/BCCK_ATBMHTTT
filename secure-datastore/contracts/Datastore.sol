// SPDX-License-Identifier: MIT
pragma solidity 0.8.24;
/// Educational local-only adaptation of Aldyaflah et al. (2023), Algorithms 1–2.
contract Datastore {
    enum Role { Guest, Reader, Writer, Admin }
    address public immutable owner;
    bool public immutable enforceRoles;
    mapping(address => Role) public roles;
    string[] private database;
    mapping(string => uint256[]) private tagindex;
    error Unauthorized();
    error InvalidInput();
    constructor(bool secure) { owner=msg.sender; roles[msg.sender]=Role.Admin; enforceRoles=secure; }
    modifier allowed(Role minimum) { if(enforceRoles && roles[msg.sender]<minimum) revert Unauthorized(); _; }
    function setRole(address account, Role role) external {
        if(roles[msg.sender]!=Role.Admin || account==owner || account==address(0)) revert Unauthorized();
        if((role==Role.Admin || roles[account]==Role.Admin) && msg.sender!=owner) revert Unauthorized();
        roles[account]=role;
    }
    function write(string calldata tag,string calldata entry) external allowed(Role.Writer) {
        if(bytes(tag).length==0 || bytes(tag).length>64 || bytes(entry).length==0 || bytes(entry).length>4096) revert InvalidInput();
        tagindex[tag].push(database.length); database.push(entry);
    }
    function read(string calldata tag) external view allowed(Role.Reader) returns(string[] memory out) {
        uint256[] storage ids=tagindex[tag]; out=new string[](ids.length);
        for(uint256 i;i<ids.length;i++) out[i]=database[ids[i]];
    }
    function size() external view allowed(Role.Reader) returns(uint256){return database.length;}
    function readRecent(uint256 n) external view allowed(Role.Reader) returns(string[] memory out){
        if(n>database.length)n=database.length; out=new string[](n);
        for(uint256 i;i<n;i++)out[i]=database[database.length-1-i];
    }
}
