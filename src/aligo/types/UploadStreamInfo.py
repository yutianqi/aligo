"""livp 上传时的 streams_info 单个流信息"""
from dataclasses import dataclass, field
from typing import List

from aligo.types import DatClass, UploadPartInfo


@dataclass
class UploadStreamInfo(DatClass):
    """streams_info[*] 仅上传 livp 格式时需要
    {
        "content_hash": "...",
        "content_hash_name": "sha1",
        "pre_hash": "...",
        "proof_code": "...",
        "proof_version": "v1",
        "size": 123,
        "part_info_list": [{"part_number": 1}]
    }
    """
    content_hash: str = None
    content_hash_name: str = 'sha1'
    pre_hash: str = None
    proof_code: str = None
    proof_version: str = None
    size: int = None
    part_info_list: List[UploadPartInfo] = field(default_factory=list)