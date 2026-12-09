; HASP4, the protection's code (401000-403d60): one object, as the original's was (#4820). It stays asm (#2745).
; Its KERNEL32 imports are declared first, in the order the original's IAT has them, which is the order LINK
; meets them in this object's symbol table (ML writes its externals in the order they're declared)
.686p
.xmm
option dotname
option casemap:none
assume cs:nothing, ds:nothing, es:nothing, ss:nothing, fs:nothing, gs:nothing
extern _GetModuleHandleA@4:near
extern _GetProcAddress@8:near
extern _LoadLibraryA@4:near
extern unk_c9e068:byte
extern unk_c9e1d1:byte
extern unk_c9e1e2:byte
extern unk_c9e1e6:byte
extern unk_c9e1f3:byte
extern unk_c9e408:byte
extern unk_c9e410:byte
extern unk_c9e526:byte
extern unk_c9e532:byte
extern unk_c9e536:byte
extern unk_c9e541:byte
extern unk_c9e545:byte
extern unk_c9e559:byte
extern unk_c9e55d:byte
extern unk_c9e573:byte
extern unk_c9e577:byte
extern unk_c9e58f:byte
extern unk_c9e593:byte
extern unk_c9e5a0:byte
extern unk_c9e5a4:byte
extern unk_c9e5b0:byte
extern unk_c9e5c6:byte
extern unk_c9e5cf:byte
extern unk_c9e5d3:byte
extern unk_c9e5dc:byte
extern unk_c9e5e0:byte
extern unk_c9e5ec:byte
extern unk_c9e5f0:byte
extern unk_c9e5fc:byte
extern unk_c9e609:byte
extern unk_c9e60d:byte
extern unk_c9e61b:byte
extern unk_c9e629:byte
extern unk_c9e635:byte
extern unk_c9e68b:byte
extern unk_c9e69c:byte
extern unk_c9e6a0:byte
extern unk_c9e6af:byte
extern unk_c9e6b3:byte
extern unk_c9e6c4:byte
extern unk_c9e6c8:byte
extern unk_c9e6dc:byte
extern unk_c9e6e0:byte
extern unk_c9e6ed:byte
extern unk_c9e6f1:byte
extern unk_c9e6fc:byte
extern unk_c9e700:byte
extern unk_c9e712:byte
extern unk_c9e716:byte
extern unk_c9e726:byte
extern unk_c9e72a:byte
extern unk_c9e730:byte
extern unk_c9e734:byte
extern unk_c9e740:byte
extern unk_c9e744:byte
extern unk_c9e752:byte
extern unk_c9e756:byte
extern unk_c9e763:byte
extern unk_c9e767:byte
extern unk_c9e775:byte
extern unk_c9e779:byte
extern unk_c9e78d:byte
extern unk_c9e799:byte
extern unk_c9e7ac:byte
extern unk_c9e7c3:byte
extern unk_c9e7d9:byte
extern unk_c9e7ea:byte
extern unk_c9e7fc:byte
extern unk_c9e808:byte
extern unk_c9e831:byte
extern unk_c9e83d:byte
extern unk_c9e841:byte
extern unk_c9e84d:byte
extern unk_c9e851:byte
extern unk_c9e862:byte
extern unk_c9e86e:byte
extern unk_c9e872:byte
extern unk_c9e87a:byte
extern unk_c9e87e:byte
extern unk_c9e882:byte
extern unk_c9e886:byte
extern unk_c9e88a:byte
extern unk_c9e88e:byte
extern unk_c9e892:byte
extern unk_c9e896:byte
extern unk_c9e0ca:byte
extern unk_c9e0d7:byte
extern unk_c9e0e1:byte
extern unk_c9e0ed:byte
extern unk_c9e0f1:byte
extern unk_c9e0f5:byte
extern unk_c9e0f9:byte
extern unk_c9e115:byte
extern unk_c9e130:byte
extern unk_c9e13e:byte
extern unk_c9e14b:byte
extern unk_c9e14f:byte
extern unk_c9e153:byte
extern unk_c9e333:byte
extern unk_c9e818:byte
extern unk_c9e82d:byte
extern unk_c9e32f:byte
extern unk_c9e866:byte
extern unk_c9e86a:byte
extern unk_c9e89a:byte
extern unk_c9e89e:byte
extern unk_c9e8a6:byte
extern unk_c9e8aa:byte
extern unk_c9e8d6:byte
extern unk_c9e8da:byte
extern unk_c9e8de:byte
extern unk_c9e8e6:byte
extern unk_c9e8ea:byte
extern unk_c9e8ee:byte
extern unk_c9e8f2:byte
extern unk_c9e8f6:byte
extern unk_c9e8fa:byte
extern unk_c9e8fe:byte
extern unk_c9e902:byte
extern unk_c9e906:byte
extern unk_c9e90a:byte
extern unk_c9e90e:byte
extern unk_c9e912:byte
extern unk_c9e916:byte
extern unk_c9e91a:byte
extern unk_c9e91e:byte
extern unk_c9e922:byte
extern unk_c9e92a:byte
extern unk_c9e92e:byte
extern unk_c9e932:byte
extern unk_c9e936:byte
extern unk_c9e93a:byte
extern unk_c9e942:byte
extern unk_c9e946:byte
extern unk_c9e94a:byte
extern unk_c9e94e:byte
extern unk_c9e952:byte
extern unk_c9e956:byte
extern unk_c9e95a:byte
extern unk_c9e95e:byte
extern unk_c9e962:byte
extern unk_c9e966:byte
extern unk_c9e96a:byte
extern unk_c9e96e:byte
extern unk_c9e972:byte
extern unk_c9e976:byte
extern unk_c9e97a:byte
extern unk_c9e97e:byte
extern unk_c9e982:byte
extern unk_c9e986:byte
extern unk_c9e98a:byte
extern unk_c9e992:byte
extern unk_c9e996:byte
extern unk_c9e99a:byte
extern unk_c9e99e:byte
extern unk_c9e9a6:byte
extern unk_c9e9c3:byte
extern unk_c9e9c7:byte
extern unk_c9e9cb:byte
extern unk_c9e9cf:byte
extern unk_c9e8c5:byte
extern unk_c9e9ae:byte
extern unk_c9e0c6:byte
extern unk_c9e18b:byte
extern unk_c9e18f:byte
extern unk_c9e157:byte
extern unk_c9e15b:byte
extern unk_c9e193:byte
extern unk_c9e197:byte
extern unk_c9e19b:byte
extern unk_c9e1a8:byte
extern unk_c9e1b8:byte
extern unk_c9e1bc:byte
extern unk_c9e1fb:byte
extern unk_c9e28f:byte
extern unk_c9e1c0:byte
extern unk_c9e8ae:byte
extern unk_c9e8b4:byte
extern unk_c9e9b2:byte
extern unk_c9e9bf:byte
extern unk_c9e3c3:byte
extern unk_c9e418:byte
extern unk_c9e93e:byte
extern unk_c9e9aa:byte
extern unk_c9e8a2:byte
extern unk_c9e8e2:byte
extern unk_c9e9b6:byte
extern unk_c9e3bb:byte
extern unk_c9e926:byte
extern unk_c9e98e:byte
extern unk_c9e452:byte
extern unk_c9e43e:byte
extern unk_c9e32b:byte
extern unk_c9e429:byte
extern unk_c9e436:byte
extern unk_c9e50b:byte
extern unk_c9e522:byte
extern unk_c9e4e5:byte
extern unk_c9e4da:byte
extern unk_c9e4cd:byte
extern unk_c9e4c2:byte
extern unk_c9e4b7:byte
extern unk_c9e4ae:byte
extern unk_c9e49e:byte
extern unk_c9e495:byte
extern unk_c9e48c:byte
extern unk_c9e465:byte
extern unk_c9e442:byte
extern unk_c9e44e:byte
extern unk_c9e45a:byte
extern unk_c9e469:byte
extern unk_c9e470:byte
extern unk_c9e474:byte
extern unk_c9e480:byte
extern unk_c9e484:byte
extern unk_c9e490:byte
extern unk_c9e499:byte
extern unk_c9e4a2:byte
extern unk_c9e4b2:byte
extern unk_c9e4bb:byte
extern unk_c9e4c6:byte
extern unk_c9e4d1:byte
extern unk_c9e4de:byte
extern unk_c9e4e9:byte
extern unk_c9e4f9:byte
extern unk_c9e4fd:byte
extern unk_c9e50f:byte
extern unk_c9e61f:byte
extern unk_c9e625:byte
extern unk_c9e639:byte
extern unk_c9e645:byte
extern unk_c9e649:byte
extern unk_c9e657:byte
extern unk_c9e65b:byte
extern unk_c9e669:byte
extern unk_c9e66d:byte
extern unk_c9e678:byte
extern unk_c9e67c:byte
extern unk_c9e687:byte
extern unk_c9e1c9:byte
extern unk_c9e1cd:byte
extern unk_c9e000:byte
extern unk_c9e058:byte
extern unk_c9e3c7:byte
extern unk_c9e3cb:byte
extern unk_c9e3d6:byte
extern unk_c9e3e3:byte
extern unk_c9e3f0:byte
extern unk_c9e3fb:byte
extern unk_c9e40c:byte
extern unk_c9e41c:byte
extern unk_c9e5c4:byte
extern unk_c9e9a2:byte
extern unk_c9e0b8:byte
extern unk_c9e0ba:byte
extern unk_c9e0bb:byte
extern unk_c9e0bc:byte
extern unk_c9e0be:byte
extern unk_c9e0c0:byte
extern unk_c9e0a8:byte
extern unk_c9e0c4:byte
public _MD5Init
public loc_401045
public _MD5Update
public loc_401079
public loc_40109c
public loc_4010bf
public loc_401101
public loc_401108
public loc_401165
public loc_40117f
public loc_401184
public loc_401186
public _MD5Final
public loc_4011c6
public loc_4011d1
public loc_4011f6
public loc_4011fd
public loc_40125a
public loc_40127d
public loc_401284
public loc_4012e2
public loc_4012e4
public _MD5Transform
public loc_401fb6
public _sub_401FBB
public _sub_402370
public loc_4023bc
public loc_402432
public loc_40249f
public loc_4024aa
public loc_4024b5
public _sub_4024C0
public _sub_402705
public _sub_402717
public loc_40272b
public loc_402771
public loc_402778
public _sub_40277A
public loc_40278e
public loc_4027cb
public _sub_4027CD
public loc_4027ea
public loc_402804
public loc_402805
public _sub_402807
public loc_402813
public loc_402824
public loc_402844
public loc_402851
public loc_40285e
public loc_40289f
public _sub_4028A2
public loc_4028c3
public loc_4028ef
public loc_402926
public loc_40295f
public loc_402986
public loc_4029c0
public loc_4029c6
public loc_4029cd
public loc_4029d6
public loc_4029ea
public loc_4029f6
public loc_402a00
public loc_402a0c
public loc_402a21
public loc_402a2a
public loc_402a30
public _sub_402A36
public loc_402add
public loc_402aed
public loc_402af4
public loc_402b02
public _sub_402B09
public _sub_402B23
public _sub_402B36
public _sub_402B40
public _sub_402B4B
public _sub_402B5C
public loc_402b67
public loc_402b83
public loc_402b8a
public _sub_402B8B
public loc_402ba8
public loc_402bb3
public loc_402bcf
public loc_402be1
public loc_402bf1
public loc_402c13
public loc_402c19
public _sub_402C1F
public loc_402c4c
public loc_402c83
public loc_402c95
public loc_402cc2
public loc_402cc8
public loc_402cde
public loc_402cf1
public loc_402d28
public loc_402d2c
public loc_402d2e
public loc_402d43
public loc_402d8a
public loc_402da6
public loc_402dac
public loc_402db2
public _sub_402DB8
public _sub_402DC5
public _sub_402DCE
public loc_402de7
public loc_402def
public _sub_402DF2
public loc_402e1c
public loc_402e24
public _sub_402E27
public loc_402e3a
public loc_402e42
public _sub_402E45
public loc_402e5c
public loc_402e64
public _sub_402E67
public _sub_402E7D
public _sub_402E8F
public _sub_402E99
public loc_402ea7
public loc_402eba
public loc_402ed3
public loc_402edb
public loc_402ee2
public loc_402ee9
public _sub_402EEB
public _sub_402EF6
public _sub_402EFF
public loc_402f0f
public _sub_402F10
public loc_402f23
public _sub_402F24
public loc_402f3b
public _sub_402F3C
public loc_402f53
public _sub_402F54
public loc_402f69
public _sub_402F6A
public loc_402f7c
public _sub_402F7D
public loc_402f90
public _sub_402F91
public loc_402fa4
public _sub_402FA5
public loc_402fb9
public _sub_402FBA
public loc_402fce
public _sub_402FCF
public loc_402fe2
public _sub_402FE3
public _sub_402FEC
public loc_40326c
public _sub_40326D
public loc_403280
public _sub_403281
public loc_403296
public _sub_403297
public _sub_4032A4
public loc_4032ac
public _sub_4032B3
public loc_4032c4
public _sub_4032C5
public loc_4032d6
public _sub_4032D7
public loc_4032e9
public _sub_4032EA
public loc_4032fb
public _sub_4032FC
public loc_40330f
public _sub_403310
public _sub_403317
public loc_403344
public loc_403350
public loc_403357
public _sub_40335F
public _sub_403379
public _sub_403396
public _sub_4033AA
public _sub_4033B2
public initMD5_
public _sub_4033CD
public md5
public _sub_4033F5
public loc_403413
public loc_403453
public loc_403478
public loc_4034f8
public loc_40354c
public loc_4035bc
public loc_4035d9
public loc_4035de
public loc_4035ef
public _sub_403638
public loc_403662
public _sub_4036C1
public loc_4036d8
public _sub_40374C
public loc_40377d
public loc_40379c
public loc_4037d3
public loc_403812
public loc_40381f
public loc_40382d
public loc_40384d
public loc_40385f
public loc_403877
public loc_403892
public loc_4038a4
public loc_4038b5
public loc_4038c4
public loc_4038d0
public loc_4038e9
public _sub_403902
public loc_403935
public loc_403963
public loc_403965
public loc_403996
public loc_4039d5
public loc_4039e3
public loc_403a1e
public loc_403a43
public loc_403a58
public loc_403a6a
public loc_403a7d
public loc_403aa8
public loc_403abe
public loc_403ad2
public loc_403ae0
public _sub_403B03
public loc_403b53
public loc_403b67
public loc_403b7b
public loc_403b7c
public _sub_403B7D
public loc_403ba3
public loc_403be1
public loc_403c0b
public _sub_403C14
public loc_403c25
public loc_403c2e
public loc_403c3c
public loc_403c65
public loc_403c6e
public loc_403c6f
public _sub_403C70
public loc_403c86
public _sub_403C88
public loc_403cda
public loc_403cdd
public loc_403cde
public loc_403ce2
public loc_403cfc
public loc_403d05
public _sub_403D07
public loc_403d37
.text segment byte public use32 'CODE'
_MD5Init:
push ebp
mov ebp, esp
push ebx
push esi
push edi
mov eax, dword ptr [ebp + 8]
mov dword ptr [eax + 4], 0
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax + 4]
mov ecx, dword ptr [ebp + 8]
mov dword ptr [ecx], eax
mov eax, dword ptr [ebp + 8]
mov dword ptr [eax + 8], 067452301h
mov eax, dword ptr [ebp + 8]
mov dword ptr [eax + 0Ch], 0EFCDAB89h
mov eax, dword ptr [ebp + 8]
mov dword ptr [eax + 010h], 098BADCFEh
mov eax, dword ptr [ebp + 8]
mov dword ptr [eax + 014h], 010325476h
jmp short loc_401045
loc_401045:
pop edi
pop esi
pop ebx
leave
ret
_MD5Update:
push ebp
mov ebp, esp
sub esp, 050h
push ebx
push esi
push edi
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax]
shr eax, 3
and eax, 03Fh
mov dword ptr [ebp - 04Ch], eax
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax]
mov ecx, dword ptr [ebp + 010h]
lea eax, [eax + ecx*8]
mov ecx, dword ptr [ebp + 8]
cmp eax, dword ptr [ecx]
jae short loc_401079
mov eax, dword ptr [ebp + 8]
inc dword ptr [eax + 4]
loc_401079:
mov eax, dword ptr [ebp + 010h]
shl eax, 3
mov ecx, dword ptr [ebp + 8]
add dword ptr [ecx], eax
mov eax, dword ptr [ebp + 010h]
shr eax, 01Dh
mov ecx, dword ptr [ebp + 8]
add dword ptr [ecx + 4], eax
cmp dword ptr [ebp - 04Ch], 0
jne short loc_4010bf
test byte ptr [ebp + 0Ch], 3
jne short loc_4010bf
loc_40109c:
cmp dword ptr [ebp + 010h], 040h
jb short loc_4010bf
mov eax, dword ptr [ebp + 0Ch]
push eax
mov eax, dword ptr [ebp + 8]
add eax, 8
push eax
call near ptr _MD5Transform
add esp, 8
sub dword ptr [ebp + 010h], 040h
add dword ptr [ebp + 0Ch], 040h
jmp short loc_40109c
loc_4010bf:
mov eax, dword ptr [ebp + 010h]
mov dword ptr [ebp - 050h], eax
dec dword ptr [ebp + 010h]
cmp dword ptr [ebp - 050h], 0
je near ptr loc_401184
mov eax, dword ptr [ebp + 0Ch]
mov al, byte ptr [eax]
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov byte ptr [ecx + edx*1 + 018h], al
inc dword ptr [ebp + 0Ch]
inc dword ptr [ebp - 04Ch]
cmp dword ptr [ebp - 04Ch], 040h
jne near ptr loc_40117f
mov dword ptr [ebp - 044h], 0
mov dword ptr [ebp - 048h], 0
jmp short loc_401108
loc_401101:
inc dword ptr [ebp - 044h]
add dword ptr [ebp - 048h], 4
loc_401108:
cmp dword ptr [ebp - 044h], 010h
jae short loc_401165
mov eax, dword ptr [ebp - 048h]
mov ecx, dword ptr [ebp + 8]
mov al, byte ptr [eax + ecx*1 + 019h]
and eax, 0FFh
shl eax, 8
mov ecx, dword ptr [ebp - 048h]
mov edx, dword ptr [ebp + 8]
mov cl, byte ptr [ecx + edx*1 + 01Bh]
and ecx, 0FFh
shl ecx, 018h
or eax, ecx
mov ecx, dword ptr [ebp - 048h]
mov edx, dword ptr [ebp + 8]
mov cl, byte ptr [ecx + edx*1 + 01Ah]
and ecx, 0FFh
shl ecx, 010h
or eax, ecx
mov ecx, dword ptr [ebp - 048h]
mov edx, dword ptr [ebp + 8]
mov cl, byte ptr [ecx + edx*1 + 018h]
and ecx, 0FFh
or eax, ecx
mov ecx, dword ptr [ebp - 044h]
mov dword ptr [ebp + ecx*4 - 040h], eax
jmp short loc_401101
loc_401165:
lea eax, [ebp - 040h]
push eax
mov eax, dword ptr [ebp + 8]
add eax, 8
push eax
call near ptr _MD5Transform
add esp, 8
mov dword ptr [ebp - 04Ch], 0
loc_40117f:
jmp near ptr loc_4010bf
loc_401184:
jmp short loc_401186
loc_401186:
pop edi
pop esi
pop ebx
leave
ret
_MD5Final:
push ebp
mov ebp, esp
sub esp, 050h
push ebx
push esi
push edi
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax]
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax + 4]
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax]
shr eax, 3
and eax, 03Fh
mov dword ptr [ebp - 050h], eax
cmp dword ptr [ebp - 050h], 038h
jl short loc_4011c6
mov eax, 078h
sub eax, dword ptr [ebp - 050h]
mov dword ptr [ebp - 044h], eax
jmp short loc_4011d1
loc_4011c6:
mov eax, 038h
sub eax, dword ptr [ebp - 050h]
mov dword ptr [ebp - 044h], eax
loc_4011d1:
mov eax, dword ptr [ebp - 044h]
push eax
push offset unk_c9e068
mov eax, dword ptr [ebp + 8]
push eax
call near ptr _MD5Update
add esp, 0Ch
mov dword ptr [ebp - 048h], 0
mov dword ptr [ebp - 04Ch], 0
jmp short loc_4011fd
loc_4011f6:
inc dword ptr [ebp - 048h]
add dword ptr [ebp - 04Ch], 4
loc_4011fd:
cmp dword ptr [ebp - 048h], 0Eh
jae short loc_40125a
mov eax, dword ptr [ebp - 04Ch]
mov ecx, dword ptr [ebp + 8]
mov al, byte ptr [eax + ecx*1 + 01Ah]
and eax, 0FFh
shl eax, 010h
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov cl, byte ptr [ecx + edx*1 + 01Bh]
and ecx, 0FFh
shl ecx, 018h
or eax, ecx
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov cl, byte ptr [ecx + edx*1 + 019h]
and ecx, 0FFh
shl ecx, 8
or eax, ecx
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov cl, byte ptr [ecx + edx*1 + 018h]
and ecx, 0FFh
or eax, ecx
mov ecx, dword ptr [ebp - 048h]
mov dword ptr [ebp + ecx*4 - 040h], eax
jmp short loc_4011f6
loc_40125a:
lea eax, [ebp - 040h]
push eax
mov eax, dword ptr [ebp + 8]
add eax, 8
push eax
call near ptr _MD5Transform
add esp, 8
mov dword ptr [ebp - 048h], 0
mov dword ptr [ebp - 04Ch], 0
jmp short loc_401284
loc_40127d:
inc dword ptr [ebp - 048h]
add dword ptr [ebp - 04Ch], 4
loc_401284:
cmp dword ptr [ebp - 048h], 4
jae short loc_4012e2
mov eax, dword ptr [ebp - 048h]
mov ecx, dword ptr [ebp + 8]
mov al, byte ptr [ecx + eax*4 + 8]
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov byte ptr [ecx + edx*1 + 058h], al
mov eax, dword ptr [ebp - 048h]
mov ecx, dword ptr [ebp + 8]
mov eax, dword ptr [ecx + eax*4 + 8]
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov byte ptr [ecx + edx*1 + 059h], ah
mov eax, dword ptr [ebp - 048h]
mov ecx, dword ptr [ebp + 8]
mov eax, dword ptr [ecx + eax*4 + 8]
shr eax, 010h
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov byte ptr [ecx + edx*1 + 05Ah], al
mov eax, dword ptr [ebp - 048h]
mov ecx, dword ptr [ebp + 8]
mov eax, dword ptr [ecx + eax*4 + 8]
shr eax, 018h
mov ecx, dword ptr [ebp - 04Ch]
mov edx, dword ptr [ebp + 8]
mov byte ptr [ecx + edx*1 + 05Bh], al
jmp short loc_40127d
loc_4012e2:
jmp short loc_4012e4
loc_4012e4:
pop edi
pop esi
pop ebx
leave
ret
_MD5Transform:
push ebp
mov ebp, esp
sub esp, 010h
push ebx
push esi
push edi
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax]
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax + 4]
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax + 8]
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp + 8]
mov eax, dword ptr [eax + 0Ch]
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 8]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx]
sub eax, 028955B88h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 7
mov ecx, dword ptr [ebp - 4]
shr ecx, 019h
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 4]
sub eax, 0173848AAh
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ch
mov ecx, dword ptr [ebp - 010h]
shr ecx, 014h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 4]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 8]
add eax, 0242070DBh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 011h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 0Fh
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 0Ch]
sub eax, 03E423112h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ah
mov ecx, dword ptr [ebp - 8]
shl ecx, 016h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 8]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 010h]
sub eax, 0A83F051h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 7
mov ecx, dword ptr [ebp - 4]
shr ecx, 019h
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 014h]
add eax, 04787C62Ah
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ch
mov ecx, dword ptr [ebp - 010h]
shr ecx, 014h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 4]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 018h]
sub eax, 057CFB9EDh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 011h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 0Fh
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 01Ch]
sub eax, 02B96AFFh
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ah
mov ecx, dword ptr [ebp - 8]
shl ecx, 016h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 8]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 020h]
add eax, 0698098D8h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 7
mov ecx, dword ptr [ebp - 4]
shr ecx, 019h
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 024h]
sub eax, 074BB0851h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ch
mov ecx, dword ptr [ebp - 010h]
shr ecx, 014h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 4]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 028h]
sub eax, 0A44Fh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 011h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 0Fh
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 02Ch]
sub eax, 076A32842h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ah
mov ecx, dword ptr [ebp - 8]
shl ecx, 016h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 8]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 030h]
add eax, 06B901122h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 7
mov ecx, dword ptr [ebp - 4]
shr ecx, 019h
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 034h]
sub eax, 02678E6Dh
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ch
mov ecx, dword ptr [ebp - 010h]
shr ecx, 014h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 4]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 038h]
sub eax, 05986BC72h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 011h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 0Fh
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 03Ch]
add eax, 049B40821h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ah
mov ecx, dword ptr [ebp - 8]
shl ecx, 016h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 4]
sub eax, 09E1DA9Eh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Bh
mov ecx, dword ptr [ebp - 4]
shl ecx, 5
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 018h]
sub eax, 03FBF4CC0h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 9
mov ecx, dword ptr [ebp - 010h]
shr ecx, 017h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 02Ch]
add eax, 0265E5A51h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Eh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 012h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx]
sub eax, 016493856h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ch
mov ecx, dword ptr [ebp - 8]
shl ecx, 014h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 014h]
sub eax, 029D0EFA3h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Bh
mov ecx, dword ptr [ebp - 4]
shl ecx, 5
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 028h]
add eax, 02441453h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 9
mov ecx, dword ptr [ebp - 010h]
shr ecx, 017h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 03Ch]
sub eax, 0275E197Fh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Eh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 012h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 010h]
sub eax, 0182C0438h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ch
mov ecx, dword ptr [ebp - 8]
shl ecx, 014h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 024h]
add eax, 021E1CDE6h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Bh
mov ecx, dword ptr [ebp - 4]
shl ecx, 5
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 038h]
sub eax, 03CC8F82Ah
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 9
mov ecx, dword ptr [ebp - 010h]
shr ecx, 017h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 0Ch]
sub eax, 0B2AF279h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Eh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 012h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 020h]
add eax, 0455A14EDh
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ch
mov ecx, dword ptr [ebp - 8]
shl ecx, 014h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
and eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 034h]
sub eax, 0561C16FBh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Bh
mov ecx, dword ptr [ebp - 4]
shl ecx, 5
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
and eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 8]
sub eax, 03105C08h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 9
mov ecx, dword ptr [ebp - 010h]
shr ecx, 017h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
and eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp - 8]
and ecx, dword ptr [ebp - 010h]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 01Ch]
add eax, 0676F02D9h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Eh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 012h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
and eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp - 0Ch]
and ecx, dword ptr [ebp - 4]
or eax, ecx
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 030h]
sub eax, 072D5B376h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Ch
mov ecx, dword ptr [ebp - 8]
shl ecx, 014h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 014h]
sub eax, 05C6BEh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Ch
mov ecx, dword ptr [ebp - 4]
shl ecx, 4
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 020h]
sub eax, 0788E097Fh
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Bh
mov ecx, dword ptr [ebp - 010h]
shr ecx, 015h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 02Ch]
add eax, 06D9D6122h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 010h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 010h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 038h]
sub eax, 021AC7F4h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 9
mov ecx, dword ptr [ebp - 8]
shl ecx, 017h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 4]
sub eax, 05B4115BCh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Ch
mov ecx, dword ptr [ebp - 4]
shl ecx, 4
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 010h]
add eax, 04BDECFA9h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Bh
mov ecx, dword ptr [ebp - 010h]
shr ecx, 015h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 01Ch]
sub eax, 0944B4A0h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 010h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 010h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 028h]
sub eax, 041404390h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 9
mov ecx, dword ptr [ebp - 8]
shl ecx, 017h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 034h]
add eax, 0289B7EC6h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Ch
mov ecx, dword ptr [ebp - 4]
shl ecx, 4
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx]
sub eax, 0155ED806h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Bh
mov ecx, dword ptr [ebp - 010h]
shr ecx, 015h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 0Ch]
sub eax, 02B10CF7Bh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 010h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 010h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 018h]
add eax, 04881D05h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 9
mov ecx, dword ptr [ebp - 8]
shl ecx, 017h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 024h]
sub eax, 0262B2FC7h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shr eax, 01Ch
mov ecx, dword ptr [ebp - 4]
shl ecx, 4
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 030h]
sub eax, 01924661Bh
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Bh
mov ecx, dword ptr [ebp - 010h]
shr ecx, 015h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 03Ch]
add eax, 01FA27CF8h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 010h
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 010h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 8]
sub eax, 03B53A99Bh
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 9
mov ecx, dword ptr [ebp - 8]
shl ecx, 017h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
or eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx]
sub eax, 0BD6DDBCh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 6
mov ecx, dword ptr [ebp - 4]
shr ecx, 01Ah
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
or eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 01Ch]
add eax, 0432AFF97h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ah
mov ecx, dword ptr [ebp - 010h]
shr ecx, 016h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
or eax, dword ptr [ebp - 010h]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 038h]
sub eax, 0546BDC59h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Fh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 011h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
or eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 014h]
sub eax, 036C5FC7h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Bh
mov ecx, dword ptr [ebp - 8]
shl ecx, 015h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
or eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 030h]
add eax, 0655B59C3h
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 6
mov ecx, dword ptr [ebp - 4]
shr ecx, 01Ah
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
or eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 0Ch]
sub eax, 070F3336Eh
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ah
mov ecx, dword ptr [ebp - 010h]
shr ecx, 016h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
or eax, dword ptr [ebp - 010h]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 028h]
sub eax, 0100B83h
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Fh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 011h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
or eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 4]
sub eax, 07A7BA22Fh
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Bh
mov ecx, dword ptr [ebp - 8]
shl ecx, 015h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
or eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 020h]
add eax, 06FA87E4Fh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 6
mov ecx, dword ptr [ebp - 4]
shr ecx, 01Ah
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
or eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 03Ch]
sub eax, 01D31920h
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ah
mov ecx, dword ptr [ebp - 010h]
shr ecx, 016h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
or eax, dword ptr [ebp - 010h]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 018h]
sub eax, 05CFEBCECh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Fh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 011h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
or eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 034h]
add eax, 04E0811A1h
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Bh
mov ecx, dword ptr [ebp - 8]
shl ecx, 015h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 010h]
not eax
or eax, dword ptr [ebp - 8]
xor eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 010h]
sub eax, 08AC817Eh
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 4]
shl eax, 6
mov ecx, dword ptr [ebp - 4]
shr ecx, 01Ah
or eax, ecx
mov dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 8]
add dword ptr [ebp - 4], eax
mov eax, dword ptr [ebp - 0Ch]
not eax
or eax, dword ptr [ebp - 4]
xor eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 02Ch]
sub eax, 042C50DCBh
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 010h]
shl eax, 0Ah
mov ecx, dword ptr [ebp - 010h]
shr ecx, 016h
or eax, ecx
mov dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 4]
add dword ptr [ebp - 010h], eax
mov eax, dword ptr [ebp - 8]
not eax
or eax, dword ptr [ebp - 010h]
xor eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 8]
add eax, 02AD7D2BBh
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 0Ch]
shl eax, 0Fh
mov ecx, dword ptr [ebp - 0Ch]
shr ecx, 011h
or eax, ecx
mov dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 010h]
add dword ptr [ebp - 0Ch], eax
mov eax, dword ptr [ebp - 4]
not eax
or eax, dword ptr [ebp - 0Ch]
xor eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 0Ch]
add eax, dword ptr [ecx + 024h]
sub eax, 014792C6Fh
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 8]
shr eax, 0Bh
mov ecx, dword ptr [ebp - 8]
shl ecx, 015h
or eax, ecx
mov dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 0Ch]
add dword ptr [ebp - 8], eax
mov eax, dword ptr [ebp - 4]
mov ecx, dword ptr [ebp + 8]
add dword ptr [ecx], eax
mov eax, dword ptr [ebp - 8]
mov ecx, dword ptr [ebp + 8]
add dword ptr [ecx + 4], eax
mov eax, dword ptr [ebp - 0Ch]
mov ecx, dword ptr [ebp + 8]
add dword ptr [ecx + 8], eax
mov eax, dword ptr [ebp - 010h]
mov ecx, dword ptr [ebp + 8]
add dword ptr [ecx + 0Ch], eax
jmp short loc_401fb6
loc_401fb6:
pop edi
pop esi
pop ebx
leave
ret
_sub_401FBB:
lea esi, ds:[unk_c9e1d1]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e1e2], eax
lea esi, ds:[unk_c9e716]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e726], eax
lea esi, ds:[unk_c9e6e0]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e6ed], eax
lea esi, ds:[unk_c9e6f1]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e6fc], eax
lea esi, ds:[unk_c9e700]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e712], eax
lea esi, ds:[unk_c9e72a]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e730], eax
lea esi, ds:[unk_c9e734]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e740], eax
lea esi, ds:[unk_c9e744]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e752], eax
lea esi, ds:[unk_c9e756]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e763], eax
lea esi, ds:[unk_c9e767]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e775], eax
lea esi, ds:[unk_c9e779]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e896], eax
lea esi, ds:[unk_c9e78d]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e892], eax
lea esi, ds:[unk_c9e799]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e88e], eax
lea esi, ds:[unk_c9e7ea]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e87e], eax
lea esi, ds:[unk_c9e7d9]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e882], eax
lea esi, ds:[unk_c9e7ac]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e88a], eax
lea esi, ds:[unk_c9e7c3]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e886], eax
lea esi, ds:[unk_c9e808]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e87a], eax
lea esi, ds:[unk_c9e7fc]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e872], eax
lea esi, ds:[unk_c9e5d3]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e5dc], eax
lea esi, ds:[unk_c9e5e0]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e5ec], eax
lea esi, ds:[unk_c9e5c6]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e5cf], eax
lea esi, ds:[unk_c9e5f0]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e86e], eax
lea esi, ds:[unk_c9e5a4]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e5b0], eax
lea esi, ds:[unk_c9e5fc]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e609], eax
lea esi, ds:[unk_c9e593]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e5a0], eax
lea esi, ds:[unk_c9e60d]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e61b], eax
lea esi, ds:[unk_c9e6c8]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e6dc], eax
lea esi, ds:[unk_c9e68b]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e69c], eax
lea esi, ds:[unk_c9e6a0]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e6af], eax
lea esi, ds:[unk_c9e6b3]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e6c4], eax
lea esi, ds:[unk_c9e577]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e58f], eax
lea esi, ds:[unk_c9e55d]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e573], eax
lea esi, ds:[unk_c9e526]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e532], eax
lea esi, ds:[unk_c9e536]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e541], eax
lea esi, ds:[unk_c9e545]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e559], eax
lea esi, ds:[unk_c9e1e6]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e1f3], eax
lea esi, ds:[unk_c9e629]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e635], eax
lea esi, ds:[unk_c9e831]
push esi
mov eax, dword ptr ds:[unk_c9e410]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e83d], eax
lea esi, ds:[unk_c9e841]
push esi
mov eax, dword ptr ds:[unk_c9e410]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e84d], eax
lea esi, ds:[unk_c9e851]
push esi
mov eax, dword ptr ds:[unk_c9e410]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e862], eax
call near ptr _sub_402370
ret
_sub_402370:
lea esi, ds:[unk_c9e818]
push esi
mov eax, dword ptr ds:[unk_c9e408]
push eax
call near ptr _GetProcAddress@8
mov dword ptr ds:[unk_c9e82d], eax
mov dword ptr ds:[unk_c9e0f5], 1
mov eax, 04000h
push eax
lea eax, ds:[unk_c9e333]
push eax
lea eax, ds:[unk_c9e0e1]
push eax
lea esi, ds:[unk_c9e5cf]
call dword ptr [esi]
cmp eax, -1
jne short loc_4023bc
mov dword ptr ds:[unk_c9e0f5], 0
loc_4023bc:
cmp dword ptr ds:[unk_c9e0f5], 0
je short loc_402432
mov eax, 04000h
push eax
lea eax, ds:[unk_c9e333]
push eax
lea eax, ds:[unk_c9e0ca]
push eax
lea esi, ds:[unk_c9e5cf]
call dword ptr [esi]
cmp eax, -1
je short loc_402432
lea eax, ds:[unk_c9e0ca]
push eax
call dword ptr ds:[unk_c9e1f3]
mov dword ptr ds:[unk_c9e0ed], eax
cmp eax, 0
je short loc_402432
lea edx, ds:[unk_c9e0f9]
push edx
push eax
call near ptr _GetProcAddress@8
cmp eax, 0
je short loc_402432
mov dword ptr ds:[unk_c9e14b], eax
mov eax, dword ptr ds:[unk_c9e0ed]
lea edx, ds:[unk_c9e130]
push edx
push eax
call near ptr _GetProcAddress@8
cmp eax, 0
je short loc_402432
mov dword ptr ds:[unk_c9e14f], eax
jmp short loc_4024aa
loc_402432:
mov eax, 04000h
push eax
lea eax, ds:[unk_c9e333]
push eax
lea eax, ds:[unk_c9e0d7]
push eax
lea esi, ds:[unk_c9e5cf]
call dword ptr [esi]
cmp eax, -1
je short loc_40249f
lea eax, ds:[unk_c9e0d7]
push eax
call dword ptr ds:[unk_c9e1f3]
mov dword ptr ds:[unk_c9e0f1], eax
cmp eax, 0
je short loc_40249f
lea edx, ds:[unk_c9e115]
push edx
push eax
call near ptr _GetProcAddress@8
cmp eax, 0
je short loc_40249f
mov dword ptr ds:[unk_c9e14b], eax
mov eax, dword ptr ds:[unk_c9e0f1]
lea edx, ds:[unk_c9e13e]
push edx
push eax
call near ptr _GetProcAddress@8
cmp eax, 0
je short loc_40249f
mov dword ptr ds:[unk_c9e14f], eax
jmp short loc_4024b5
loc_40249f:
mov dword ptr ds:[unk_c9e153], 0
ret
loc_4024aa:
mov dword ptr ds:[unk_c9e153], 1
ret
loc_4024b5:
mov dword ptr ds:[unk_c9e153], 2
ret
_sub_4024C0:
mov eax, offset _sub_402DB8
mov dword ptr ds:[unk_c9e9cb], eax
mov eax, offset _sub_402B5C
mov dword ptr ds:[unk_c9e89a], eax
mov eax, offset _sub_402B8B
mov dword ptr ds:[unk_c9e8a6], eax
mov eax, offset _sub_402C1F
mov dword ptr ds:[unk_c9e9c3], eax
mov eax, offset _sub_402DCE
mov dword ptr ds:[unk_c9e97e], eax
mov eax, offset _sub_402DF2
mov dword ptr ds:[unk_c9e982], eax
mov eax, offset _sub_402E27
mov dword ptr ds:[unk_c9e89e], eax
mov eax, offset _sub_402E45
mov dword ptr ds:[unk_c9e986], eax
mov eax, offset _sub_402DC5
mov dword ptr ds:[unk_c9e32f], eax
mov eax, offset _sub_402717
mov dword ptr ds:[unk_c9e8de], eax
mov eax, offset _sub_402807
mov dword ptr ds:[unk_c9e866], eax
mov eax, offset _sub_4027CD
mov dword ptr ds:[unk_c9e86a], eax
mov eax, offset _sub_40277A
mov dword ptr ds:[unk_c9e8da], eax
mov eax, offset _sub_402A36
mov dword ptr ds:[unk_c9e8aa], eax
mov eax, offset unk_c9e9cf
mov dword ptr ds:[unk_c9e9c7], eax
mov eax, offset _sub_402B4B
mov dword ptr ds:[unk_c9e922], eax
mov eax, offset md5
mov dword ptr ds:[unk_c9e8ea], eax
mov eax, offset _sub_4033CD
mov dword ptr ds:[unk_c9e8ee], eax
mov eax, offset initMD5_
mov dword ptr ds:[unk_c9e8f2], eax
mov eax, offset _sub_402705
mov dword ptr ds:[unk_c9e8f6], eax
mov eax, offset _sub_402B36
mov dword ptr ds:[unk_c9e902], eax
mov eax, offset _sub_402B40
mov dword ptr ds:[unk_c9e8fe], eax
mov eax, offset _sub_402B23
mov dword ptr ds:[unk_c9e8fa], eax
mov eax, offset _sub_402B09
mov dword ptr ds:[unk_c9e906], eax
mov eax, offset _sub_4033AA
mov dword ptr ds:[unk_c9e90a], eax
mov eax, offset _sub_403396
mov dword ptr ds:[unk_c9e90e], eax
mov eax, offset _sub_403317
mov dword ptr ds:[unk_c9e916], eax
mov eax, offset _sub_40335F
mov dword ptr ds:[unk_c9e91a], eax
mov eax, offset _sub_403379
mov dword ptr ds:[unk_c9e912], eax
mov eax, offset _sub_402E8F
mov dword ptr ds:[unk_c9e9a6], eax
mov eax, offset _sub_402E99
mov dword ptr ds:[unk_c9e98a], eax
mov eax, offset _sub_402EEB
mov dword ptr ds:[unk_c9e8e6], eax
mov eax, offset _sub_402EF6
mov dword ptr ds:[unk_c9e992], eax
mov eax, offset _sub_402E67
mov dword ptr ds:[unk_c9e99e], eax
mov eax, offset _sub_4032A4
mov dword ptr ds:[unk_c9e996], eax
mov eax, offset _sub_402E7D
mov dword ptr ds:[unk_c9e99a], eax
mov eax, offset _sub_40326D
mov dword ptr ds:[unk_c9e976], eax
mov eax, offset _sub_403281
mov dword ptr ds:[unk_c9e91e], eax
mov eax, offset _sub_403297
mov dword ptr ds:[unk_c9e97a], eax
mov eax, offset _sub_402FEC
mov dword ptr ds:[unk_c9e972], eax
mov eax, offset _sub_402FE3
mov dword ptr ds:[unk_c9e96e], eax
mov eax, offset _sub_402FCF
mov dword ptr ds:[unk_c9e96a], eax
mov eax, offset _sub_402FBA
mov dword ptr ds:[unk_c9e966], eax
mov eax, offset _sub_402FA5
mov dword ptr ds:[unk_c9e962], eax
mov eax, offset _sub_402F91
mov dword ptr ds:[unk_c9e95e], eax
mov eax, offset _sub_402F7D
mov dword ptr ds:[unk_c9e95a], eax
mov eax, offset _sub_402F6A
mov dword ptr ds:[unk_c9e956], eax
mov eax, offset _sub_402F54
mov dword ptr ds:[unk_c9e952], eax
mov eax, offset _sub_402F3C
mov dword ptr ds:[unk_c9e94e], eax
mov eax, offset _sub_402F24
mov dword ptr ds:[unk_c9e94a], eax
mov eax, offset _sub_402EFF
mov dword ptr ds:[unk_c9e946], eax
mov eax, offset _sub_402F10
mov dword ptr ds:[unk_c9e942], eax
mov eax, offset _sub_4032B3
mov dword ptr ds:[unk_c9e93a], eax
mov eax, offset _sub_4032C5
mov dword ptr ds:[unk_c9e936], eax
mov eax, offset _sub_4032D7
mov dword ptr ds:[unk_c9e932], eax
mov eax, offset _sub_4032EA
mov dword ptr ds:[unk_c9e92e], eax
mov eax, offset _sub_4032FC
mov dword ptr ds:[unk_c9e8d6], eax
mov eax, offset _sub_403310
mov dword ptr ds:[unk_c9e92a], eax
ret
_sub_402705:
push ecx
push edx
push esi
push edi
push ebp
push ebx
call dword ptr ds:[unk_c9e730]
pop ebp
pop edi
pop esi
pop edx
pop ecx
ret
_sub_402717:
pushad
cmp dword ptr ds:[unk_c9e9ae], 1
je short loc_40272b
push ecx
push edx
call dword ptr ds:[unk_c9e740]
jmp short loc_402778
loc_40272b:
push edx
push ecx
lea eax, ds:[unk_c9e8c5]
push 0
push 080h
push 3
push 0
push 0
push 0C0000000h
push eax
call dword ptr ds:[unk_c9e872]
pop ecx
pop edx
cmp eax, -1
je short loc_402771
push eax
push 0
push 0
push ecx
push edx
push 0
push 0
push 3
push eax
call dword ptr ds:[unk_c9e87a]
call dword ptr ds:[unk_c9e86e]
sub eax, eax
jmp short loc_402778
loc_402771:
popad
mov eax, 0FFFFFF9Ch
ret
loc_402778:
popad
ret
_sub_40277A:
pushad
cmp dword ptr ds:[unk_c9e9ae], 1
je short loc_40278e
push ecx
push edx
call dword ptr ds:[unk_c9e752]
jmp short loc_4027cb
loc_40278e:
push edx
push ecx
lea eax, ds:[unk_c9e8c5]
push 0
push 080h
push 3
push 0
push 0
push 0C0000000h
push eax
call dword ptr ds:[unk_c9e872]
pop ecx
pop edx
push eax
push 0
push 0
push ecx
push edx
push 0
push 0
push 4
push eax
call dword ptr ds:[unk_c9e87a]
call dword ptr ds:[unk_c9e86e]
loc_4027cb:
popad
ret
_sub_4027CD:
pushad
push eax
push ecx
push edx
test ax, 1
je short loc_4027ea
push ecx
push edx
call dword ptr ds:[unk_c9e763]
cmp eax, 0
je short loc_4027ea
pop edx
pop ecx
pop eax
stc
jmp short loc_402805
loc_4027ea:
pop edx
pop ecx
pop eax
test ax, 2
je short loc_402804
push ecx
push edx
call dword ptr ds:[unk_c9e775]
cmp ax, 0
je short loc_402804
stc
jmp short loc_402805
loc_402804:
clc
loc_402805:
popad
ret
_sub_402807:
call near ptr _sub_4028A2
cmp eax, 1
je short loc_402813
jmp short loc_402844
loc_402813:
cmp dword ptr ds:[unk_c9e82d], 0
jne short loc_402824
xor eax, eax
mov ebx, 1
ret
loc_402824:
call dword ptr ds:[unk_c9e896]
lea ebx, ds:[unk_c9e0c6]
push ebx
push eax
call dword ptr ds:[unk_c9e82d]
cmp eax, 0
je short loc_40289f
mov eax, dword ptr ds:[unk_c9e0c6]
jmp short loc_40289f
loc_402844:
cmp dword ptr ds:[unk_c9e153], 2
je short loc_402851
xor eax, eax
jmp short loc_40289f
loc_402851:
cmp dword ptr ds:[unk_c9e14b], 0
jne short loc_40285e
xor eax, eax
jmp short loc_40289f
loc_40285e:
lea eax, ds:[unk_c9e18b]
push eax
lea eax, ds:[unk_c9e18f]
push eax
mov eax, 4
push eax
mov eax, 0FFFFFFFFh
push eax
push 0
call dword ptr ds:[unk_c9e14b]
mov eax, dword ptr ds:[unk_c9e18f]
mov eax, dword ptr [eax]
mov dword ptr ds:[unk_c9e0c6], eax
mov eax, dword ptr ds:[unk_c9e18f]
push eax
call dword ptr ds:[unk_c9e14f]
mov eax, dword ptr ds:[unk_c9e0c6]
jmp short loc_40289f
loc_40289f:
xor ebx, ebx
ret
_sub_4028A2:
lea eax, ds:[unk_c9e1fb]
mov dword ptr [eax], 094h
push eax
call dword ptr ds:[unk_c9e61b]
lea eax, ds:[unk_c9e1fb]
cmp dword ptr [eax + 4], 5
jae short loc_4028c3
jmp short loc_4028ef
loc_4028c3:
lea eax, ds:[unk_c9e28f]
mov dword ptr [eax], 09Ch
push eax
call dword ptr ds:[unk_c9e61b]
lea eax, ds:[unk_c9e28f]
and word ptr [eax + 098h], 010h
jne near ptr loc_402a30
jmp near ptr loc_402a2a
loc_4028ef:
mov dword ptr ds:[unk_c9e157], 0
lea eax, ds:[unk_c9e157]
push eax
lea eax, ds:[unk_c9e15b]
push eax
push 080000002h
call dword ptr ds:[unk_c9e83d]
cmp eax, 0
je short loc_402926
mov dword ptr ds:[unk_c9e1bc], 0
jmp near ptr loc_402a21
loc_402926:
lea eax, ds:[unk_c9e193]
push eax
push 0
lea eax, ds:[unk_c9e197]
push eax
push 0
lea eax, ds:[unk_c9e19b]
push eax
push dword ptr ds:[unk_c9e157]
call dword ptr ds:[unk_c9e862]
cmp eax, 0
je short loc_40295f
mov dword ptr ds:[unk_c9e1bc], 0
jmp near ptr loc_402a0c
loc_40295f:
push dword ptr ds:[unk_c9e193]
push 040h
call dword ptr ds:[unk_c9e532]
mov dword ptr ds:[unk_c9e1b8], eax
cmp eax, 0
jne short loc_402986
mov dword ptr ds:[unk_c9e1bc], 0
jmp near ptr loc_402a0c
loc_402986:
lea eax, ds:[unk_c9e193]
push eax
push dword ptr ds:[unk_c9e1b8]
lea eax, ds:[unk_c9e197]
push eax
push 0
lea eax, ds:[unk_c9e19b]
push eax
push dword ptr ds:[unk_c9e157]
call dword ptr ds:[unk_c9e862]
cmp eax, 0
je short loc_4029c0
mov dword ptr ds:[unk_c9e1bc], 0
jmp short loc_402a00
loc_4029c0:
mov esi, dword ptr ds:[unk_c9e1b8]
loc_4029c6:
mov edi, esi
mov ecx, 0
loc_4029cd:
cmp byte ptr [edi], 0
je short loc_4029d6
inc ecx
inc edi
jmp short loc_4029cd
loc_4029d6:
lea edi, ds:[unk_c9e1a8]
repe cmpsb
je short loc_4029ea
add esi, ecx
inc esi
cmp byte ptr [esi], 0
je short loc_4029f6
jmp short loc_4029c6
loc_4029ea:
mov dword ptr ds:[unk_c9e1bc], 1
jmp short loc_402a00
loc_4029f6:
mov dword ptr ds:[unk_c9e1bc], 0
loc_402a00:
push dword ptr ds:[unk_c9e1b8]
call dword ptr ds:[unk_c9e541]
loc_402a0c:
cmp dword ptr ds:[unk_c9e157], 0
je short loc_402a21
mov eax, dword ptr ds:[unk_c9e157]
push eax
call dword ptr ds:[unk_c9e84d]
loc_402a21:
cmp dword ptr ds:[unk_c9e1bc], 0
jne short loc_402a30
loc_402a2a:
mov eax, 0
ret
loc_402a30:
mov eax, 1
ret
_sub_402A36:
push ebx
push ecx
push edx
push esi
push edi
push ebp
test byte ptr ds:[unk_c9e1c0], 2
jne near ptr loc_402aed
push 0
push 0
push 3
push 0
push 3
push 0C0000000h
lea eax, ds:[unk_c9e8b4]
push eax
call dword ptr ds:[unk_c9e872]
cmp eax, -1
je near ptr loc_402af4
mov esi, offset unk_c9e9b2
mov dword ptr [esi], eax
lea eax, ds:[unk_c9e8ae]
mov word ptr [eax], 0
mov dword ptr [eax + 2], 0
push 0
lea eax, ds:[unk_c9e9bf]
push eax
push 6
lea eax, ds:[unk_c9e8ae]
push eax
push 6
lea eax, ds:[unk_c9e8ae]
push eax
push 09C402450h
lea esi, ds:[unk_c9e9b2]
push dword ptr [esi]
call dword ptr ds:[unk_c9e87a]
cmp eax, 0
je short loc_402add
lea eax, ds:[unk_c9e8ae]
cmp word ptr [eax + 2], 0FAFAh
jne short loc_402add
lea eax, ds:[unk_c9e8ae]
cmp word ptr [eax + 4], 0400h
jb short loc_402add
mov eax, 0
jmp short loc_402b02
loc_402add:
lea esi, ds:[unk_c9e9b2]
push dword ptr [esi]
call dword ptr ds:[unk_c9e86e]
jmp short loc_402af4
loc_402aed:
mov eax, 0FFFFFFFFh
jmp short loc_402b02
loc_402af4:
or byte ptr ds:[unk_c9e1c0], 2
mov eax, 0FFFFFFFFh
jmp short loc_402b02
loc_402b02:
pop ebp
pop edi
pop esi
pop edx
pop ecx
pop ebx
ret
_sub_402B09:
push ecx
push edx
push esi
push edi
push ebp
push ebx
push 0
push ebp
push eax
push 0
push 0
call dword ptr ds:[unk_c9e6ed]
pop ebp
pop edi
pop esi
pop edx
pop ecx
ret
_sub_402B23:
push ecx
push edx
push esi
push edi
push ebp
push eax
push ebx
call dword ptr ds:[unk_c9e726]
pop ebp
pop edi
pop esi
pop edx
pop ecx
ret
_sub_402B36:
pushad
push eax
call dword ptr ds:[unk_c9e6fc]
popad
ret
_sub_402B40:
pushad
push eax
push ebx
call dword ptr ds:[unk_c9e712]
popad
ret
_sub_402B4B:
lea esi, ds:[unk_c9e418]
push dword ptr [esi]
lea esi, ds:[unk_c9e3c3]
call dword ptr [esi]
ret
_sub_402B5C:
cmp dword ptr ds:[unk_c9e9ae], 0Ah
je short loc_402b67
jmp short loc_402b8a
loc_402b67:
push 0
push 4
mov eax, dword ptr ds:[unk_c9e9aa]
push eax
call dword ptr ds:[unk_c9e93e]
cmp eax, 1
jne short loc_402b83
mov eax, 0
jmp short loc_402b8a
loc_402b83:
mov eax, 0FFFFFF9Ch
jmp short loc_402b8a
loc_402b8a:
ret
_sub_402B8B:
cmp dword ptr ds:[unk_c9e9ae], 2
je short loc_402bcf
cmp dword ptr ds:[unk_c9e9ae], 1
je short loc_402bb3
cmp dword ptr ds:[unk_c9e9ae], 0Ah
je short loc_402ba8
jmp short loc_402c13
loc_402ba8:
cmp dword ptr ds:[unk_c9e8e2], 0Ah
je short loc_402c13
jmp short loc_402c19
loc_402bb3:
call near ptr _sub_402A36
cmp eax, 0
jne short loc_402be1
lea eax, ds:[unk_c9e8b4]
mov dword ptr ds:[unk_c9e8a2], 09C402800h
jmp short loc_402bf1
loc_402bcf:
lea eax, ds:[unk_c9e9b6]
mov dword ptr ds:[unk_c9e8a2], 09C402800h
jmp short loc_402bf1
loc_402be1:
lea eax, ds:[unk_c9e8c5]
mov dword ptr ds:[unk_c9e8a2], 2
loc_402bf1:
push 0
push 0
push 3
push 0
push 3
push 0C0000000h
push eax
call dword ptr ds:[unk_c9e872]
cmp eax, -1
je short loc_402c19
mov esi, offset unk_c9e9b2
mov dword ptr [esi], eax
loc_402c13:
mov eax, 0
ret
loc_402c19:
mov eax, 0FFFFFF9Ch
ret
_sub_402C1F:
cmp dword ptr ds:[unk_c9e9ae], 2
je near ptr loc_402d43
cmp dword ptr ds:[unk_c9e9ae], 1
je near ptr loc_402d43
push esi
lea esi, ds:[unk_c9e98e]
cmp dword ptr [esi], 028h
jb short loc_402c83
cmp dword ptr [esi], 031h
ja short loc_402c4c
jmp short loc_402c95
loc_402c4c:
cmp dword ptr [esi], 058h
je short loc_402c95
cmp dword ptr [esi], 059h
je short loc_402c95
cmp dword ptr [esi], 034h
je short loc_402c95
cmp dword ptr [esi], 035h
je short loc_402c95
cmp dword ptr [esi], 060h
je short loc_402c95
cmp dword ptr [esi], 055h
je short loc_402c95
cmp dword ptr [esi], 064h
je short loc_402c95
cmp dword ptr [esi], 065h
je short loc_402c95
cmp dword ptr [esi], 078h
je short loc_402c95
cmp dword ptr [esi], 079h
je short loc_402c95
cmp dword ptr [esi], 07Dh
je short loc_402c95
loc_402c83:
lea esi, ds:[unk_c9e8e2]
cmp dword ptr [esi], 0Ah
je short loc_402c95
mov eax, 0FFFFFF9Ch
pop esi
ret
loc_402c95:
pop esi
push 0
push 3
lea eax, ds:[unk_c9e926]
push eax
call dword ptr ds:[unk_c9e93e]
lea esi, ds:[unk_c9e9aa]
mov esi, dword ptr [esi]
mov eax, 0
cmp dword ptr ds:[unk_c9e926], 048h
jne short loc_402cc2
add esi, 040h
jmp short loc_402cc8
loc_402cc2:
add esi, dword ptr ds:[unk_c9e926]
loc_402cc8:
cmp dword ptr [esi], 0
je short loc_402cde
lea edi, ds:[unk_c9e3bb]
mov dword ptr [edi], esi
mov dword ptr [edi + 4], 0
mov eax, edi
loc_402cde:
push eax
lea esi, ds:[unk_c9e98e]
cmp dword ptr [esi], 028h
jb short loc_402d28
cmp dword ptr [esi], 031h
ja short loc_402cf1
jmp short loc_402d2c
loc_402cf1:
cmp dword ptr [esi], 058h
je short loc_402d2c
cmp dword ptr [esi], 059h
je short loc_402d2c
cmp dword ptr [esi], 034h
je short loc_402d2c
cmp dword ptr [esi], 035h
je short loc_402d2c
cmp dword ptr [esi], 060h
je short loc_402d2c
cmp dword ptr [esi], 055h
je short loc_402d2c
cmp dword ptr [esi], 064h
je short loc_402d2c
cmp dword ptr [esi], 065h
je short loc_402d2c
cmp dword ptr [esi], 078h
je short loc_402d2c
cmp dword ptr [esi], 079h
je short loc_402d2c
cmp dword ptr [esi], 07Dh
je short loc_402d2c
loc_402d28:
push 0
jmp short loc_402d2e
loc_402d2c:
push 1
loc_402d2e:
lea esi, ds:[unk_c9e9aa]
mov eax, dword ptr [esi]
push eax
call dword ptr ds:[unk_c9e93e]
mov eax, 0
ret
loc_402d43:
push 0
lea eax, ds:[unk_c9e9bf]
push eax
push dword ptr ds:[unk_c9e926]
lea esi, ds:[unk_c9e9aa]
mov eax, dword ptr [esi]
push eax
push dword ptr ds:[unk_c9e926]
lea esi, ds:[unk_c9e9aa]
mov eax, dword ptr [esi]
push eax
push dword ptr ds:[unk_c9e8a2]
lea esi, ds:[unk_c9e9b2]
push dword ptr [esi]
call dword ptr ds:[unk_c9e87a]
cmp eax, 0
je short loc_402dac
jmp short loc_402d8a
cmp eax, 0
je short loc_402dac
loc_402d8a:
cmp dword ptr ds:[unk_c9e926], 8
je short loc_402da6
lea esi, ds:[unk_c9e9b2]
push dword ptr [esi]
call dword ptr ds:[unk_c9e86e]
cmp eax, 0
je short loc_402db2
loc_402da6:
mov eax, 0
ret
loc_402dac:
mov eax, 0FFFFFF9Bh
ret
loc_402db2:
mov eax, 0FFFFFF9Ah
ret
_sub_402DB8:
push ecx
push edx
push esi
call dword ptr ds:[unk_c9e609]
pop esi
pop edx
pop ecx
ret
_sub_402DC5:
push esi
call dword ptr ds:[unk_c9e5a0]
pop esi
ret
_sub_402DCE:
push esi
push edi
push eax
lea eax, ds:[unk_c9e333]
push eax
push edx
call dword ptr ds:[unk_c9e5cf]
cmp eax, -1
je short loc_402de7
clc
jmp short loc_402def
loc_402de7:
call near ptr _sub_402DC5
stc
jmp short loc_402def
loc_402def:
pop edi
pop esi
ret
_sub_402DF2:
push esi
push edi
push 0
lea eax, ds:[unk_c9e452]
push eax
push ecx
push edx
and ebx, 0FFFFh
push ebx
call dword ptr ds:[unk_c9e5dc]
cmp eax, 0
je short loc_402e1c
lea esi, ds:[unk_c9e452]
mov eax, dword ptr [esi]
clc
jmp short loc_402e24
loc_402e1c:
call near ptr _sub_402DC5
stc
jmp short loc_402e24
loc_402e24:
pop edi
pop esi
ret
_sub_402E27:
push esi
push edi
push 0
push eax
call dword ptr ds:[unk_c9e5ec]
cmp eax, 0
je short loc_402e3a
clc
jmp short loc_402e42
loc_402e3a:
call near ptr _sub_402DC5
stc
jmp short loc_402e42
loc_402e42:
pop edi
pop esi
ret
_sub_402E45:
push esi
push edi
and ebx, 0FFFFh
push ebx
call dword ptr ds:[unk_c9e86e]
cmp eax, 0
je short loc_402e5c
clc
jmp short loc_402e64
loc_402e5c:
call near ptr _sub_402DC5
stc
jmp short loc_402e64
loc_402e64:
pop edi
pop esi
ret
_sub_402E67:
push esi
push ebx
push ecx
push edx
push eax
mov eax, 040h
push eax
call dword ptr ds:[unk_c9e532]
pop edx
pop ecx
pop ebx
pop esi
ret
_sub_402E7D:
push edi
push esi
push ebx
push ecx
push edx
push eax
call dword ptr ds:[unk_c9e541]
pop edx
pop ecx
pop ebx
pop esi
pop edi
ret
_sub_402E8F:
push esi
push ebx
call dword ptr ds:[unk_c9e43e]
pop esi
ret
_sub_402E99:
push esi
lea eax, ds:[unk_c9e43e]
cmp dword ptr [eax], 0
je short loc_402ea7
jmp short loc_402edb
loc_402ea7:
lea eax, ds:[unk_c9e429]
push eax
call near ptr _LoadLibraryA@4
cmp eax, 0
jne short loc_402eba
jmp short loc_402ee2
loc_402eba:
mov dword ptr ds:[unk_c9e32b], eax
lea ebx, ds:[unk_c9e436]
push ebx
push eax
call near ptr _GetProcAddress@8
cmp eax, 0
jne short loc_402ed3
jmp short loc_402ee2
loc_402ed3:
lea esi, ds:[unk_c9e43e]
mov dword ptr [esi], eax
loc_402edb:
mov eax, 0
jmp short loc_402ee9
loc_402ee2:
mov eax, 0FFFFFFFFh
jmp short loc_402ee9
loc_402ee9:
pop esi
ret
_sub_402EEB:
mov eax, dword ptr ds:[unk_c9e32b]
call near ptr _sub_4032C5
ret
_sub_402EF6:
push esi
call dword ptr ds:[unk_c9e559]
pop esi
ret
_sub_402EFF:
call dword ptr ds:[unk_c9e50b]
cmp eax, -1
jne short loc_402f0f
call near ptr _sub_4033B2
loc_402f0f:
ret
_sub_402F10:
push esi
call dword ptr ds:[unk_c9e522]
call dword ptr [esi]
cmp eax, -1
jne short loc_402f23
call near ptr _sub_4033B2
loc_402f23:
ret
_sub_402F24:
push ecx
push edi
push 0
push ebx
push esi
push eax
call dword ptr ds:[unk_c9e4e5]
cmp eax, -1
jne short loc_402f3b
call near ptr _sub_4033B2
loc_402f3b:
ret
_sub_402F3C:
push ecx
push edi
push 0
push ebx
push esi
push eax
call dword ptr ds:[unk_c9e4da]
cmp eax, -1
jne short loc_402f53
call near ptr _sub_4033B2
loc_402f53:
ret
_sub_402F54:
push esi
push edx
push ecx
push ebx
push eax
call dword ptr ds:[unk_c9e4cd]
cmp eax, -1
jne short loc_402f69
call near ptr _sub_4033B2
loc_402f69:
ret
_sub_402F6A:
push ebx
push eax
call dword ptr ds:[unk_c9e4c2]
cmp eax, -1
jne short loc_402f7c
call near ptr _sub_4033B2
loc_402f7c:
ret
_sub_402F7D:
push ebx
push esi
push eax
call dword ptr ds:[unk_c9e4b7]
cmp eax, -1
jne short loc_402f90
call near ptr _sub_4033B2
loc_402f90:
ret
_sub_402F91:
push edi
push esi
push eax
call dword ptr ds:[unk_c9e4ae]
cmp eax, -1
jne short loc_402fa4
call near ptr _sub_4033B2
loc_402fa4:
ret
_sub_402FA5:
push eax
push ebx
push ecx
push edx
call dword ptr ds:[unk_c9e49e]
cmp eax, -1
jne short loc_402fb9
call near ptr _sub_4033B2
loc_402fb9:
ret
_sub_402FBA:
push eax
push ebx
push esi
push edx
call dword ptr ds:[unk_c9e495]
cmp eax, -1
jne short loc_402fce
call near ptr _sub_4033B2
loc_402fce:
ret
_sub_402FCF:
push eax
push ebx
push ecx
call dword ptr ds:[unk_c9e48c]
cmp eax, -1
jne short loc_402fe2
call near ptr _sub_4033B2
loc_402fe2:
ret
_sub_402FE3:
push eax
push ebx
call dword ptr ds:[unk_c9e465]
ret
_sub_402FEC:
lea edx, ds:[unk_c9e442]
push edx
call near ptr _LoadLibraryA@4
cmp eax, 0
je near ptr loc_40326c
push eax
lea esi, ds:[unk_c9e44e]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e45a]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e465]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4e9]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4f9]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e469]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e470]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e67c]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e687]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e474]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e480]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e484]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e48c]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e490]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e495]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e499]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e49e]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4a2]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4ae]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4b2]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4b7]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4bb]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4c2]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4c6]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4cd]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4d1]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4da]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4de]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e4e5]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e4fd]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e50b]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e50f]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e522]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e61f]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e625]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e639]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e645]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e649]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e657]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e65b]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e669]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e66d]
push esi
lea esi, ds:[unk_c9e44e]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e678]
mov dword ptr [esi], eax
pop eax
loc_40326c:
ret
_sub_40326D:
push eax
push ebx
push ecx
call dword ptr ds:[unk_c9e470]
cmp eax, -1
jne short loc_403280
call near ptr _sub_4033B2
loc_403280:
ret
_sub_403281:
push eax
push ebx
push ecx
push edx
push edi
call dword ptr ds:[unk_c9e687]
cmp eax, -1
jne short loc_403296
call near ptr _sub_4033B2
loc_403296:
ret
_sub_403297:
xor eax, eax
mov ax, dx
push eax
call dword ptr ds:[unk_c9e480]
ret
_sub_4032A4:
push ebp
mov ebp, esp
push ebx
push esi
push edi
jmp short loc_4032ac
loc_4032ac:
pop edi
pop esi
pop ebx
leave
ret 4
_sub_4032B3:
push eax
call dword ptr ds:[unk_c9e625]
cmp eax, -1
jne short loc_4032c4
call near ptr _sub_4033B2
loc_4032c4:
ret
_sub_4032C5:
push eax
call dword ptr ds:[unk_c9e635]
cmp eax, -1
jne short loc_4032d6
call near ptr _sub_4033B2
loc_4032d6:
ret
_sub_4032D7:
push ebx
push eax
call dword ptr ds:[unk_c9e645]
cmp eax, -1
jne short loc_4032e9
call near ptr _sub_4033B2
loc_4032e9:
ret
_sub_4032EA:
push eax
call dword ptr ds:[unk_c9e657]
cmp eax, -1
jne short loc_4032fb
call near ptr _sub_4033B2
loc_4032fb:
ret
_sub_4032FC:
push ebx
push ecx
push eax
call dword ptr ds:[unk_c9e669]
cmp eax, -1
jne short loc_40330f
call near ptr _sub_4033B2
loc_40330f:
ret
_sub_403310:
call dword ptr ds:[unk_c9e678]
ret
_sub_403317:
push ecx
push edx
cmp eax, 0
jne short loc_403350
push ebx
push ebx
mov eax, 1
push eax
mov eax, 01F0003h
push eax
call dword ptr ds:[unk_c9e6af]
pop ebx
cmp eax, 0
jne short loc_403344
call near ptr _sub_40335F
mov dword ptr ds:[unk_c9e1c9], eax
jmp short loc_403357
loc_403344:
mov dword ptr ds:[unk_c9e1c9], eax
call near ptr _sub_403379
jmp short loc_403350
loc_403350:
mov dword ptr ds:[unk_c9e1c9], eax
jmp short loc_403357
loc_403357:
mov eax, dword ptr ds:[unk_c9e1c9]
pop edx
pop ecx
ret
_sub_40335F:
push ebx
mov eax, 0Ah
push eax
mov eax, 0
push eax
mov eax, 0
push eax
call dword ptr ds:[unk_c9e6c4]
ret
_sub_403379:
push eax
push ecx
push edx
mov ebx, eax
lea eax, ds:[unk_c9e1cd]
push eax
mov eax, 1
push eax
push ebx
call dword ptr ds:[unk_c9e69c]
pop edx
pop ecx
pop eax
ret
_sub_403396:
push ecx
push edx
mov ebx, eax
mov eax, 0Ah
push eax
push ebx
call dword ptr ds:[unk_c9e6dc]
pop edx
pop ecx
ret
_sub_4033AA:
push eax
call dword ptr ds:[unk_c9e86e]
ret
_sub_4033B2:
push eax
call dword ptr ds:[unk_c9e4f9]
mov ebx, eax
pop eax
ret
initMD5_:
lea eax, ds:[unk_c9e000]
push eax
call near ptr _MD5Init
add esp, 4
ret
_sub_4033CD:
push ecx
push esi
lea eax, ds:[unk_c9e000]
push eax
call near ptr _MD5Update
add esp, 0Ch
ret
md5:
lea eax, ds:[unk_c9e000]
push eax
call near ptr _MD5Final
add esp, 4
lea esi, ds:[unk_c9e058]
ret
_sub_4033F5:
pushad
lea esi, ds:[unk_c9e9ae]
cmp dword ptr [esi], -1
je short loc_403413
pushad
lea esi, ds:[unk_c9e573]
call dword ptr [esi]
lea esi, ds:[unk_c9e9a2]
mov dword ptr [esi], eax
popad
loc_403413:
lea esi, ds:[unk_c9e9ae]
cmp dword ptr [esi], -1
jne near ptr loc_4035de
lea eax, ds:[unk_c9e3e3]
push eax
call near ptr _GetModuleHandleA@4
lea esi, ds:[unk_c9e408]
mov dword ptr [esi], eax
lea eax, ds:[unk_c9e3f0]
push eax
call near ptr _GetModuleHandleA@4
cmp eax, 0
jne short loc_403453
lea eax, ds:[unk_c9e3f0]
push eax
call near ptr _LoadLibraryA@4
loc_403453:
lea esi, ds:[unk_c9e40c]
mov dword ptr [esi], eax
lea eax, ds:[unk_c9e3fb]
push eax
call near ptr _GetModuleHandleA@4
cmp eax, 0
jne short loc_403478
lea eax, ds:[unk_c9e3fb]
push eax
call near ptr _LoadLibraryA@4
loc_403478:
lea esi, ds:[unk_c9e410]
mov dword ptr [esi], eax
call near ptr _sub_401FBB
lea esi, ds:[unk_c9e573]
call dword ptr [esi]
lea esi, ds:[unk_c9e9a2]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e1fb]
mov dword ptr [esi], 094h
push esi
lea esi, ds:[unk_c9e61b]
call dword ptr [esi]
lea esi, ds:[unk_c9e1fb]
mov eax, dword ptr [esi + 010h]
lea esi, ds:[unk_c9e9ae]
mov dword ptr [esi], eax
cmp eax, 2
je near ptr loc_4035d9
cmp eax, 1
je near ptr loc_4035d9
lea eax, ds:[unk_c9e3cb]
push eax
lea esi, ds:[unk_c9e408]
mov eax, dword ptr [esi]
push eax
call near ptr _GetProcAddress@8
cmp eax, 0
jne short loc_4034f8
lea esi, ds:[unk_c9e9ae]
mov dword ptr [esi], 0Ch
jmp near ptr loc_4035bc
loc_4034f8:
lea esi, ds:[unk_c9e3c7]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e408]
mov eax, dword ptr [esi]
lea esi, ds:[unk_c9e3d6]
push esi
push eax
call near ptr _GetProcAddress@8
lea esi, ds:[unk_c9e3c3]
mov dword ptr [esi], eax
mov eax, 04000h
push eax
lea eax, ds:[unk_c9e333]
push eax
lea eax, ds:[unk_c9e41c]
push eax
lea esi, ds:[unk_c9e5cf]
call dword ptr [esi]
cmp eax, -1
jne short loc_40354c
lea esi, ds:[unk_c9e9ae]
mov dword ptr [esi], 0Dh
jmp short loc_4035bc
loc_40354c:
lea esi, ds:[unk_c9e9ae]
mov dword ptr [esi], 0Bh
push 0
lea esi, ds:[unk_c9e1e2]
call dword ptr [esi]
lea esi, ds:[unk_c9e418]
mov dword ptr [esi], eax
push 0
push 0
lea eax, ds:[unk_c9e93e]
push eax
push 3
push 2
lea eax, ds:[unk_c9e41c]
push eax
lea esi, ds:[unk_c9e418]
mov eax, dword ptr [esi]
push eax
lea esi, ds:[unk_c9e3c7]
call dword ptr [esi]
push 0
push 2
lea esi, ds:[unk_c9e5c4]
push esi
lea esi, ds:[unk_c9e93e]
call dword ptr [esi]
lea esi, ds:[unk_c9e5c4]
cmp word ptr [esi], 0
je short loc_4035bc
lea esi, ds:[unk_c9e9ae]
mov dword ptr [esi], 0Ah
loc_4035bc:
push esi
push eax
lea esi, ds:[unk_c9e8e2]
mov eax, dword ptr ds:[unk_c9e9ae]
mov dword ptr [esi], eax
lea esi, ds:[unk_c9e9ae]
mov dword ptr [esi], 0Ah
pop eax
pop esi
loc_4035d9:
call near ptr _sub_4024C0
loc_4035de:
popad
call near ptr _sub_403B03
jb short loc_4035ef
lea ebp, ds:[unk_c9e9c7]
call dword ptr [ebp]
loc_4035ef:
pushad
lea esi, ds:[unk_c9e9a2]
push dword ptr [esi]
lea esi, ds:[unk_c9e58f]
call dword ptr [esi]
popad
ret
add byte ptr [ecx], al
add al, byte ptr [ebx]
add al, 018h
db 019h,05h,06h,07h,08h,09h ; sbb dword ptr [0x9080706], eax
or cl, byte ptr [ebx]
or al, 0Dh
push cs
adc al, 01Bh
add byte ptr [ecx], al
add al, byte ptr [ebx]
add al, 5
push es
pop es
or byte ptr [ecx], cl
or cl, byte ptr [ebx]
push cs
db 0Fh,010h,011h ; movups xmm2, xmmword ptr [ecx]
adc dl, byte ptr [ebx]
adc al, 021h
adc eax, 019181716h
sbb bl, byte ptr [ebx]
sbb al, 01Dh
push ds
pop ds
and byte ptr [edx], ah
db 028h,050h
_sub_403638:
mov eax, dword ptr [esp + 8]
push ebx
push ebp
push esi
mov ecx, dword ptr [eax]
push edi
mov edi, dword ptr [esp + 014h]
lea ebp, [eax + 8]
mov dword ptr [esp + 014h], 0Ch
mov edx, dword ptr [edi + 4]
add edx, ecx
mov ecx, dword ptr [edi]
mov dword ptr [edi + 4], edx
mov edx, dword ptr [eax + 4]
add ecx, edx
mov dword ptr [edi], ecx
loc_403662:
mov ebx, dword ptr [edi]
mov ecx, dword ptr [edi + 4]
mov esi, ebx
mov edx, ebx
shr esi, 4
xor edx, ecx
and esi, 01Fh
mov ecx, 020h
mov eax, edx
sub ecx, esi
add ebp, 8
shr eax, cl
mov ecx, esi
shl edx, cl
mov ecx, 020h
or eax, edx
mov edx, dword ptr [ebp - 8]
sub eax, edx
mov edx, eax
mov dword ptr [edi + 4], eax
shr edx, 7
and edx, 01Fh
xor eax, ebx
sub ecx, edx
mov esi, eax
shr esi, cl
mov ecx, edx
mov edx, dword ptr [ebp - 4]
shl eax, cl
or esi, eax
mov eax, dword ptr [esp + 014h]
add esi, edx
dec eax
mov dword ptr [edi], esi
mov dword ptr [esp + 014h], eax
jne short loc_403662
pop edi
pop esi
pop ebp
pop ebx
ret
_sub_4036C1:
mov eax, dword ptr [esp + 8]
push ebx
push ebp
push esi
push edi
mov edi, dword ptr [esp + 014h]
lea ebp, [eax + 060h]
mov dword ptr [esp + 014h], 0Ch
loc_4036d8:
mov ebx, dword ptr [edi + 4]
mov edx, dword ptr [edi]
mov ecx, dword ptr [ebp + 4]
mov esi, ebx
shr esi, 7
sub edx, ecx
and esi, 01Fh
mov ecx, 020h
mov eax, edx
sub ecx, esi
sub ebp, 8
shl eax, cl
mov ecx, esi
shr edx, cl
or eax, edx
xor eax, ebx
mov dword ptr [edi], eax
mov ecx, dword ptr [ebp + 8]
mov edx, eax
shr edx, 4
lea esi, [ebx + ecx*1]
and edx, 01Fh
mov ecx, 020h
mov ebx, esi
sub ecx, edx
shl ebx, cl
mov ecx, edx
shr esi, cl
or ebx, esi
xor ebx, eax
mov eax, dword ptr [esp + 014h]
dec eax
mov dword ptr [edi + 4], ebx
mov dword ptr [esp + 014h], eax
jne short loc_4036d8
mov eax, dword ptr [esp + 018h]
mov esi, dword ptr [edi]
mov ecx, ebx
mov edx, dword ptr [eax + 4]
sub esi, edx
mov dword ptr [edi], esi
mov eax, dword ptr [eax]
sub ecx, eax
mov dword ptr [edi + 4], ecx
pop edi
pop esi
pop ebp
pop ebx
ret
_sub_40374C:
sub esp, 088h
mov eax, dword ptr [esp + 090h]
push ebx
push esi
mov esi, dword ptr [esp + 094h]
lea ebx, [eax + 7]
shr ebx, 3
and eax, 7
mov dword ptr [esp + 018h], ebx
mov dword ptr [esp + 010h], eax
jne short loc_40377d
mov dword ptr [esp + 010h], 8
loc_40377d:
push ebp
push edi
lea eax, [ebx - 1]
xor edx, edx
xor ecx, ecx
xor edi, edi
test eax, eax
mov dword ptr [esp + 014h], edx
mov dword ptr [esp + 010h], ecx
mov dword ptr [esp + 01Ch], edi
jbe near ptr loc_40384d
loc_40379c:
mov ebp, dword ptr [esi]
xor ebp, ecx
mov ecx, dword ptr [esi + 4]
xor ecx, edx
mov dword ptr [esi], ebp
test edi, edi
mov dword ptr [esi + 4], ecx
jne short loc_40381f
cmp ebx, 2
push edi
jbe short loc_403812
lea eax, [esp + 02Ch]
push eax
push esi
call near ptr _sub_403B7D
mov edi, dword ptr [esp + 034h]
add esp, 0Ch
mov dword ptr [esp + 030h], edi
lea eax, [esp + 030h]
mov ebx, 019h
loc_4037d3:
mov ecx, dword ptr [eax]
mov edx, dword ptr [esp + 02Ch]
add ecx, edx
mov ebp, edi
mov dword ptr [eax + 4], ecx
mov edx, dword ptr [eax]
and edx, 01Fh
mov ecx, 020h
sub ecx, edx
add eax, 4
shl ebp, cl
mov ecx, edx
mov edx, ebp
mov ebp, edi
shr ebp, cl
or edx, ebp
mov ebp, dword ptr [esp + 034h]
xor ebp, edx
dec ebx
mov dword ptr [esp + 034h], ebp
jne short loc_4037d3
mov ebx, dword ptr [esp + 020h]
mov edi, dword ptr [esp + 01Ch]
jmp short loc_40382d
loc_403812:
push 0
push esi
call near ptr _sub_403B7D
add esp, 0Ch
jmp short loc_40382d
loc_40381f:
lea eax, [esp + 030h]
push eax
push esi
call near ptr _sub_403638
add esp, 8
loc_40382d:
mov ecx, dword ptr [esi]
mov edx, dword ptr [esi + 4]
add esi, 8
inc edi
lea eax, [ebx - 1]
mov dword ptr [esp + 010h], ecx
cmp edi, eax
mov dword ptr [esp + 014h], edx
mov dword ptr [esp + 01Ch], edi
jb near ptr loc_40379c
loc_40384d:
mov eax, dword ptr [esp + 018h]
xor edi, edi
test eax, eax
jbe short loc_403877
mov ebp, esi
lea ecx, [esp + 010h]
sub ebp, ecx
loc_40385f:
mov cl, byte ptr [esp + edi*1 + 010h]
lea eax, [esp + edi*1 + 010h]
mov dl, byte ptr [eax + ebp*1]
xor cl, dl
inc edi
mov byte ptr [eax], cl
mov eax, dword ptr [esp + 018h]
cmp edi, eax
jb short loc_40385f
loc_403877:
pop edi
cmp ebx, 2
pop ebp
jbe short loc_403892
lea eax, [esp + 028h]
lea ecx, [esp + 8]
push eax
push ecx
call near ptr _sub_403638
add esp, 8
jmp short loc_4038b5
loc_403892:
cmp ebx, 1
jne short loc_4038a4
mov edx, dword ptr [esi]
mov eax, dword ptr [esi + 4]
mov dword ptr [esp + 8], edx
mov dword ptr [esp + 0Ch], eax
loc_4038a4:
push 0
lea ecx, [esp + 0Ch]
push 0
push ecx
call near ptr _sub_403B7D
add esp, 0Ch
loc_4038b5:
cmp ebx, 1
jbe short loc_4038e9
mov ecx, dword ptr [esp + 010h]
xor eax, eax
test ecx, ecx
jbe short loc_4038d0
loc_4038c4:
mov dl, byte ptr [eax + esi*1 - 8]
mov byte ptr [eax + esi*1], dl
inc eax
cmp eax, ecx
jb short loc_4038c4
loc_4038d0:
mov eax, dword ptr [esp + 8]
mov ecx, dword ptr [esp + 0Ch]
mov dword ptr [esi - 8], eax
mov dword ptr [esi - 4], ecx
pop esi
xor eax, eax
pop ebx
add esp, 088h
ret
loc_4038e9:
mov edx, dword ptr [esp + 8]
mov eax, dword ptr [esp + 0Ch]
mov dword ptr [esi], edx
mov dword ptr [esi + 4], eax
pop esi
xor eax, eax
pop ebx
add esp, 088h
ret
db 090h
_sub_403902:
sub esp, 090h
mov eax, dword ptr [esp + 098h]
push ebx
mov ebx, dword ptr [esp + 098h]
push ebp
lea ebp, [eax + 7]
push esi
shr ebp, 3
and eax, 7
push edi
mov dword ptr [esp + 028h], ebp
mov dword ptr [esp + 020h], eax
jne short loc_403935
mov dword ptr [esp + 020h], 8
loc_403935:
xor edx, edx
cmp ebp, 1
mov dword ptr [esp + 014h], edx
mov dword ptr [esp + 010h], edx
mov dword ptr [esp + 018h], edx
mov dword ptr [esp + 01Ch], edx
jbe near ptr loc_403a1e
lea eax, [ebp - 2]
xor esi, esi
cmp eax, edx
mov dword ptr [esp + 024h], esi
jbe near ptr loc_403a1e
jmp short loc_403965
loc_403963:
xor edx, edx
loc_403965:
mov eax, dword ptr [ebx]
mov ecx, dword ptr [ebx + 4]
cmp esi, edx
mov dword ptr [esp + 018h], eax
mov dword ptr [esp + 01Ch], ecx
jne short loc_4039d5
push edx
lea edx, [esp + 034h]
push edx
push ebx
call near ptr _sub_403B7D
mov esi, dword ptr [esp + 03Ch]
add esp, 0Ch
mov dword ptr [esp + 038h], esi
lea eax, [esp + 038h]
mov edi, 019h
loc_403996:
mov ecx, dword ptr [eax]
mov edx, dword ptr [esp + 034h]
add ecx, edx
mov ebp, esi
mov dword ptr [eax + 4], ecx
mov edx, dword ptr [eax]
and edx, 01Fh
mov ecx, 020h
sub ecx, edx
add eax, 4
shl ebp, cl
mov ecx, edx
mov edx, ebp
mov ebp, esi
shr ebp, cl
or edx, ebp
mov ebp, dword ptr [esp + 03Ch]
xor ebp, edx
dec edi
mov dword ptr [esp + 03Ch], ebp
jne short loc_403996
mov ebp, dword ptr [esp + 028h]
mov esi, dword ptr [esp + 024h]
jmp short loc_4039e3
loc_4039d5:
lea eax, [esp + 038h]
push eax
push ebx
call near ptr _sub_4036C1
add esp, 8
loc_4039e3:
mov ecx, dword ptr [esp + 010h]
mov edx, dword ptr [ebx]
mov eax, dword ptr [ebx + 4]
xor edx, ecx
mov dword ptr [ebx], edx
mov edx, dword ptr [esp + 014h]
mov ecx, dword ptr [esp + 01Ch]
xor eax, edx
mov dword ptr [ebx + 4], eax
mov eax, dword ptr [esp + 018h]
mov dword ptr [esp + 010h], eax
add ebx, 8
inc esi
lea eax, [ebp - 2]
cmp esi, eax
mov dword ptr [esp + 014h], ecx
mov dword ptr [esp + 024h], esi
jb near ptr loc_403963
xor edx, edx
loc_403a1e:
mov ecx, dword ptr [esp + 020h]
mov dword ptr [esp + 010h], edx
cmp ecx, edx
mov dword ptr [esp + 014h], edx
jbe short loc_403a43
mov eax, ecx
lea esi, [ebx + 8]
lea edi, [esp + 010h]
shr ecx, 2
rep movsd
mov ecx, eax
and ecx, 3
rep movsb
loc_403a43:
cmp ebp, 1
jne short loc_403a58
push edx
push edx
push ebx
call near ptr _sub_403B7D
add esp, 0Ch
jmp near ptr loc_403ae0
loc_403a58:
cmp ebp, 2
jne short loc_403a6a
push edx
push edx
push ebx
call near ptr _sub_403B7D
add esp, 0Ch
jmp short loc_403a7d
loc_403a6a:
lea ecx, [esp + 038h]
push ecx
push ebx
call near ptr _sub_4036C1
add esp, 8
cmp ebp, 1
jbe short loc_403ae0
loc_403a7d:
mov edx, dword ptr [ebx]
mov esi, dword ptr [esp + 010h]
mov eax, dword ptr [ebx + 4]
mov edi, dword ptr [esp + 020h]
xor esi, edx
mov edx, dword ptr [esp + 014h]
xor edx, eax
xor eax, eax
test edi, edi
mov dword ptr [esp + 010h], esi
mov dword ptr [esp + 014h], edx
jbe short loc_403abe
mov ecx, ebx
lea edx, [esp + 010h]
sub ecx, edx
loc_403aa8:
mov dl, byte ptr [ebx + eax*1 + 8]
lea esi, [esp + eax*1 + 010h]
inc eax
mov byte ptr [ecx + esi*1], dl
mov dl, byte ptr [esi]
mov byte ptr [ebx + eax*1 + 7], dl
cmp eax, edi
jb short loc_403aa8
loc_403abe:
cmp ebp, 2
jne short loc_403ad2
push 0
push 0
push ebx
call near ptr _sub_403B7D
add esp, 0Ch
jmp short loc_403ae0
loc_403ad2:
lea eax, [esp + 038h]
push eax
push ebx
call near ptr _sub_4036C1
add esp, 8
loc_403ae0:
mov ecx, dword ptr [esp + 018h]
mov edx, dword ptr [ebx]
mov eax, dword ptr [ebx + 4]
xor edx, ecx
mov dword ptr [ebx], edx
mov edx, dword ptr [esp + 01Ch]
xor eax, edx
pop edi
pop esi
mov dword ptr [ebx + 4], eax
pop ebp
xor eax, eax
pop ebx
add esp, 090h
ret
_sub_403B03:
call near ptr _sub_403C88
jb short loc_403b7b
call near ptr _sub_403C70
jae short loc_403b7c
call near ptr _sub_403C14
jb short loc_403b7b
mov word ptr ds:[unk_c9e0b8], di
mov byte ptr ds:[unk_c9e0ba], bh
mov byte ptr ds:[unk_c9e0bb], bl
mov word ptr ds:[unk_c9e0bc], cx
mov word ptr ds:[unk_c9e0be], dx
mov byte ptr ds:[unk_c9e0ba], bh
cmp bh, 03Ch
je short loc_403b53
cmp bh, 058h
je short loc_403b53
cmp bh, 03Dh
je short loc_403b67
cmp bh, 059h
je short loc_403b67
loc_403b53:
mov dword ptr ds:[unk_c9e0c0], esp
push esi
push eax
call near ptr _sub_40374C
add esp, 8
xor ecx, ecx
jmp short loc_403b7b
loc_403b67:
mov dword ptr ds:[unk_c9e0c0], esp
push esi
push eax
call near ptr _sub_403902
add esp, 8
xor ecx, ecx
jmp short loc_403b7b
loc_403b7b:
stc
loc_403b7c:
ret
_sub_403B7D:
push ebp
mov ebp, esp
pushad
push es
push ds
mov ecx, 8
mov esi, dword ptr [ebp + 8]
lea edi, ds:[unk_c9e0a8]
rep movsb
mov esi, 8
cmp dword ptr [ebp + 0Ch], 0
je short loc_403ba3
mov esi, 010h
loc_403ba3:
mov di, word ptr ds:[unk_c9e0b8]
mov bh, byte ptr ds:[unk_c9e0ba]
mov bl, byte ptr ds:[unk_c9e0bb]
mov cx, word ptr ds:[unk_c9e0bc]
mov dx, word ptr ds:[unk_c9e0be]
lea eax, ds:[unk_c9e0a8]
push ebp
lea ebp, ds:[unk_c9e9c7]
call dword ptr [ebp]
cmp ecx, 0
je short loc_403be1
mov esp, dword ptr ds:[unk_c9e0c0]
db 0EBh,09Ah ; jmp 0x403b7b
loc_403be1:
pop ebp
mov ecx, 8
lea esi, ds:[unk_c9e0a8]
mov edi, dword ptr [ebp + 8]
rep movsb
cmp dword ptr [ebp + 0Ch], 0
je short loc_403c0b
mov ecx, 8
lea esi, ds:[unk_c9e0a8]
add esi, 8
mov edi, dword ptr [ebp + 0Ch]
rep movsb
loc_403c0b:
pop eax
mov ds, eax
pop eax
mov es, eax
popad
pop ebp
ret
_sub_403C14:
cmp esi, 8
jae short loc_403c3c
cmp bh, 058h
je short loc_403c25
cmp bh, 059h
je short loc_403c25
jmp short loc_403c2e
loc_403c25:
mov word ptr ds:[unk_c9e0c4], 018h
loc_403c2e:
xor eax, eax
xor ebx, ebx
xor edx, edx
mov ecx, 0FFFFFFF9h
stc
jmp short loc_403c6f
loc_403c3c:
push eax
push edx
push ecx
push edi
mov edx, eax
mov ecx, esi
mov eax, 3
call near ptr _sub_4027CD
pop edi
pop ecx
pop edx
pop eax
jae short loc_403c6f
mov ecx, 0FFFFFFF7h
cmp bh, 058h
je short loc_403c65
cmp bh, 059h
je short loc_403c65
jmp short loc_403c6e
loc_403c65:
mov word ptr ds:[unk_c9e0c4], 018h
loc_403c6e:
stc
loc_403c6f:
ret
_sub_403C70:
cmp bh, 03Ch
je short loc_403c86
cmp bh, 03Dh
je short loc_403c86
cmp bh, 058h
je short loc_403c86
cmp bh, 059h
je short loc_403c86
clc
ret
loc_403c86:
stc
ret
_sub_403C88:
cmp bh, 028h
je short loc_403ce2
cmp bh, 028h
jb short loc_403cdd
cmp bh, 030h
jbe short loc_403cda
cmp bh, 035h
je short loc_403cda
cmp bh, 034h
je short loc_403cda
cmp bh, 055h
je short loc_403cda
cmp bh, 060h
je short loc_403cda
cmp bh, 064h
je short loc_403cda
cmp bh, 078h
je short loc_403cda
cmp bh, 079h
je short loc_403cda
cmp bh, 07Dh
je short loc_403cda
cmp bh, 065h
je short loc_403cda
cmp bh, 066h
je short loc_403cda
cmp bh, 058h
je short loc_403cda
cmp bh, 059h
je short loc_403cda
cmp bh, 068h
je short loc_403cda
jmp short loc_403cdd
loc_403cda:
clc
jmp short loc_403cde
loc_403cdd:
stc
loc_403cde:
jae short loc_403cfc
jmp short loc_403d05
loc_403ce2:
cmp word ptr ds:[unk_c9e0c4], 0
je short loc_403d05
xor eax, eax
mov ax, word ptr ds:[unk_c9e0c4]
xor ebx, ebx
xor ecx, ecx
xor edx, edx
stc
ret
loc_403cfc:
mov word ptr ds:[unk_c9e0c4], 0
loc_403d05:
clc
ret
_sub_403D07:
push ebp
mov ebp, esp
push eax
push ebx
push ecx
push edx
push edi
push esi
mov esi, dword ptr [ebp + 01Ch]
mov edi, dword ptr [esi]
mov ebx, 0
mov ebx, dword ptr [ebp + 8]
mov bh, bl
mov bl, 0
add ebx, dword ptr [ebp + 010h]
mov eax, dword ptr [ebp + 0Ch]
mov ecx, dword ptr [ebp + 014h]
mov edx, dword ptr [ebp + 018h]
cmp bh, 032h
jb short loc_403d37
mov esi, dword ptr [ebp + 028h]
mov eax, dword ptr [esi]
loc_403d37:
mov esi, dword ptr [ebp + 020h]
mov esi, dword ptr [esi]
push ebp
call near ptr _sub_4033F5
pop ebp
mov edi, dword ptr [ebp + 01Ch]
mov dword ptr [edi], eax
mov edi, dword ptr [ebp + 020h]
mov dword ptr [edi], ebx
mov edi, dword ptr [ebp + 024h]
mov dword ptr [edi], ecx
mov edi, dword ptr [ebp + 028h]
mov dword ptr [edi], edx
pop esi
pop edi
pop edx
pop ecx
pop ebx
pop eax
pop ebp
ret
db 0CCh
.text ends
end
