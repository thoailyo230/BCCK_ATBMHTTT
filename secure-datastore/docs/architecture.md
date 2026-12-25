# Kiến trúc

V0: payload -> Datastore không bật RBAC

V1: payload -> Datastore bật RBAC

V1-IPFS: payload -> IPFS -> CID -> Datastore bật RBAC

V2: payload -> AES-GCM -> IPFS -> CID -> Datastore bật RBAC

Đọc V2: tag -> CID -> IPFS cat -> vault -> payload

Thu hồi V2: vault.revoke(id)
