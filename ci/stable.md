# Snow 4.9.y port log

The experimental branch is separate from snow. It targets the Kirin 970 configuration. No device boot or hardware compatibility claim. The stable series is no longer maintained upstream.

## 4.9.337 feature freeze

The 4.9.337 port commit is the reference for hardware regression. Pin the full commit, generated configuration and artifact digest. Keep the shipping device tree, charging policy and clock settings unchanged. No new features, releases or merge to `snow` during this freeze. Track a regression fix separately, document its reproducer and rollback, rerun the affected matrix and identify the replacement build explicitly. A green build alone never lifts this freeze.

Before a device trial, verify the identity and integrity of the original recovery set. Collect a baseline on the running image, use a supervised independent supply, change one variable and verify boot, storage, USB, suspend, thermal management, camera and rollback. External modules require separate checks against the exact build. No hardware result is claimed here.

## 4.9.337 功能冻结

实机回归以本次移植提交、生成配置和产物摘要为准。冻结期间保持机型设备树、充电管理和频率策略不变，暂停新功能、发版及合入 `snow`。如需修复回归，单独记录复现条件、修复提交和回退路径，重跑受影响的测试并重新标定候选。构建通过不会自动解冻。

上机前单独确认授权，核对原机恢复材料，先在当前系统留基线。使用有人看护的独立电源，一次只改一个变量。回归覆盖启动、存储、USB、休眠、温控、相机和回退。树外模块单独复核。当前没有实机结果。

## 4.9.200 → 4.9.201

- Base 43d289a37. [Upstream incremental patch](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.200-201.xz), SHA-256 `82820c3944f5294682dcf2aeb34ded2241624e5b129730003d6fe1b25addf689`. The full Linux 4.9.200 tarball was used for three-way comparisons.
- 84 paths reviewed. 78 direct applications plus i915, e1000, qmi_wwan and USB configfs adaptations. The two cxgb4 callbacks already omit the redundant skb frees. No Tegra PCI host file exists here.
- Preserve Android setup, disconnect, accessory and Huawei workqueue handling in the guarded configfs callbacks. Keep the Huawei EP0 cleanup. Initialize the new lock before driver registration.
- Recheck the exact Linux release, strict modpost, executable CFC, CFC graph, FunctionFS symbol, and both Android kernel packages for each step. Hardware acceptance still needs boot, ADB reconnect, USB mode switches, suspend/resume, charging and camera tests. A Kirin build does not exercise unrelated architectures or every modified driver.

## 中文摘要

本分支不改变 snow 的版本。首个增量涉及 84 个路径，实际修改 82 个。cxgb4 的两处改动已存在，仓库没有 Tegra PCI 驱动。USB 合并保留 Android 与华为的控制请求、配件断开及 EP0 清理逻辑。构建和打包检查只能覆盖当前配置，硬件行为仍待实测。每次升级单独保存来源、差异与验证结果。

## 4.9.202 · Kirin 970 ARM64

Port the USB gadget DMA, Bluetooth, CPU mitigation helpers and shared KVM changes. Preserve Huawei idle notifiers and convert all users of kvm_lock together. This is a target-specific port. Defer x86 TAA and iTLB multihit code, their sysfs reporting and documentation because the vendor tree lacks the prerequisite x86 framework. No claim of x86 coverage.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.201-202.xz) SHA-256 `7c7e4711504779283b3c52cba00675c32454a4331cf3e9448a1abc36bf1fe5ec`

## 4.9.203 · Kirin 970 ARM64

Keep the HiSilicon SPI guard around the OF warning. Snow F2FS already restores UID/GID alongside project quota handling. The two Intel PFSID macros are absent with no consumers. Retain ARM64 PAN fixups. This is a Kirin-targeted port.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.202-203.xz) SHA-256 `6be331f79ff9981b191e194ca04bec4886633d4ea1b516449a2a74ff646ec6b2`

## 4.9.204 · Kirin 970 ARM64

Guard vDSO generation for external modules without removing the kpatch guard. Adapt three USB serial IDs to Snow's reserved-interface bitmap and merge OCFS2 read cleanup. Three F2FS changes were already present. Defer the missing PowerPC and x86 mitigation prerequisites and associated documentation, absent Keystone host and objtool generator, and the ASUS WMI series that depends on a newer quirk table.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.203-204.xz) SHA-256 `3907487f78a43cca61cf2d7478955ef461000a630d2c298a0ac3dd0de18354c4`

## 4.9.205 · Kirin 970 ARM64

Apply both upstream paths directly, including the SO_MARK revert in net/core/sock.c. The CAP_NET_ADMIN check is retained. All prior Kirin-specific exclusions still apply.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.204-205.xz) SHA-256 `6402af934925b9ed4fceefe84c53e6ab8c4138c6842410e869957e1e2a63e0e8`

## 4.9.206 · Kirin 970 ARM64

Retain task and stack cleanup on ARM64 secondary boot failure. Keep the vendor MicroBlaze strip rule. Adapt FEC runtime PM to the local IPG clock lifecycle and release the netdev last. Merge mlx5 debugfs setup. Two absent regulator drivers (Palmas and TPS65910) are outside the port.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.205-206.xz) SHA-256 `6a5882e95ff5fa934d322bcc2bee6501f2002085a93617de7852a07b3de48adc`

## 4.9.207 · Kirin 970 ARM64

Keep the single configfs lock initialization from 4.9.201. Adapt UAS capacity flags, thermal polling and TCP SACK accounting to the vendor branches. Apply the x86 shared MSR update only. The TAA helper and the s390 zfcp helper are absent.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.206-207.xz) SHA-256 `b8934da102a3b95bcb59a1a4f9ea16799d69943f4e0f6aaa4f5bd47c105a0c1c`

## 4.9.208 · Kirin 970 ARM64

Preserve HiSilicon pinned timer state in the WRITE_ONCE updates and clear the UFS descriptor before unlocking. Adapt Btrfs replay cleanup, iSCSI task reassignment and the existing eSDHC quirk. Tegra SLINK already pairs runtime prepare/enable with disable/unprepare. Skip absent powerpc security, max8907 regulator and objtool opcode sources.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.207-208.xz) SHA-256 `28441f58e1ee63eb21c7a8c6491ae126922f653fbb1e4949cbfb5fb196c66bf1`

## 4.9.209 · Kirin 970 ARM64

Keep HiSilicon LB mappings while changing ARM64 execute-only semantics. Pair devfreq list initialization with safe error removal and release via device references only. No immutable governor branch here. Adapt Telit to the pointer-based blacklist and check replay operation counts inline in nfsd. Skip absent ab8500 and rn5t618 regulators.
Do not stop an unstarted governor. Undo userspace and Mali allocations on failed sysfs setup.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.208-209.xz) SHA-256 `30239deaecb4621c0d9b56c05fcb41799435b879e3e1a43dae5428e3e000a7f8`

## 4.9.210 · Kirin 970 ARM64

Use the local pointer-based option table for Telit FN980 SBL, restrict ZLP to outbound transfers, and translate nine existing flag-based entries to equivalent interface masks. Bound the bitmap lookup by BITS_PER_LONG.
Supply the missing SIM7600 interface 7 mask found by compiling the optional driver.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.209-210.xz) SHA-256 `936b18320893f0857f46ffed27a344977e9f07ed9b35d212a574f659d5f735b9`

## 4.9.211 · Kirin 970 ARM64

Preserve HiSilicon HKIP registration and flush the TLB in create_mapping_late for all vendor call sites, including the split text and constant data updates. Use the linear alias in fixmap setup and retain the Fusion target bound check.
Restore the TETRA ID macro continuation so all five IDs are compiled.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.210-211.xz) SHA-256 `dd4d43bd50fc3c6532fefcd8c7e513ee8319f5840c0ae9c9dddcd79260186152`

## 4.9.212 · Kirin 970 ARM64

Preserve HiSilicon maximum-load tracking while using the allocated load array consistently. Bring the LLC negative-length guard into the common skb cleanup path. Five absent regulator drivers (pv88060, pv88080, pv88090, tps65086 and wm831x-dcdc) are outside this tree.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.211-212.xz) SHA-256 `b35672196dfbc3457a16cc14644b28060ce1e77de86ef9efdb829038bf8e2c43`

## 4.9.213 · Kirin 970 ARM64

Track the additional ARM64 compressed image targets without replacing the vendor DTB rules. The Snow build still produces Image.gz.
The vendor DWC3 core uses dwc3_set_prtcap to reset the port direction at teardown.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.212-213.xz) SHA-256 `baf7d9579645347b57701f4fcd8388866795c13895514e8b07bf81e41d24d4f7`

## 4.9.214 · Kirin 970 ARM64

Use the vendor backing_dev_info pointer while initializing the DM request handler before loading a table. UFS already propagates the WLUN failure and retains its Huawei UE check. Adapt VMREAD error handling to the local emulation context. Skip absent x86 TSX and Keystone PCI sources.
Omit the unused second vmx/vmx.c source introduced here and deleted in 4.9.215.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.213-214.xz) SHA-256 `1f3023c0e8a1b98eeb192812b8f94590142095f860afec4697cf0c20d93dc8f1`

## 4.9.215 · Kirin 970 ARM64

Keep Huawei USB quirks and the conditional iSCSI task path. Align ext4 writeback locking and its get_context callback with the vendor signature. Include the prerequisite stable ALSA priority-queue API. Bound RAM disk minors including dynamic Huawei IDs. xt_bpf already checks the length. Skip absent Intel reload, rk808 regulator and objtool sources and the transient x86 file omitted in 4.9.214.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.214-215.xz) SHA-256 `0de1bae910efc29b44620031044e64704f8f970f578005ad9fdbc4268729e7e9`

**4.9.215 follow-up.** Use the corrected build after 8b2d4ea12. Only the eCryptfs tag 1 cleanup correction from [4.9.216](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.215-216.xz) is included early. Skip this already applied hunk on the next port.

## 4.9.216 · Kirin 970 ARM64

eCryptfs tag 1 cleanup is already present from 14fbbb4cc. Validate WDAT access widths before conversion in both resource paths. Restore the Dell 5821e interface 0 prerequisite alongside interface 1.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.215-216.xz) SHA-256 `0a9da159f0c9846f7236466913914bc27451a58de6baa4c0d32ba1f47f4d76ea`
Reviewed vendor context for TUN writability, Intel RX workqueue failure, huge-page head selection and repeated SCTP ABORT checks.

## 4.9.217 · Kirin 970 ARM64

Apply the ACPI watchdog opt-out at both vendor entry points. Use the batched classid helper for both task flows with rescheduling after unlocking. Preserve the local batman-adv context.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.216-217.xz) SHA-256 `a57009ea761c8db19333e0864f4d170f188ade78ed6050757b2584f400cdeb6c`

## 4.9.218 · Kirin 970 ARM64

Preserve the Huawei SMP stop interval and SLUB sanitizer, using the same freelist snapshot as the compare-exchange. Keep find_vmap_area and the local SCSI limit annotation. Map four USB serial entries to local interface masks. TILE has a legacy vmalloc helper outside ARM64 coverage.
The x86 VMX call uses the local emulate_instruction helper.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.217-218.xz) SHA-256 `3624325a1e755c5ca4ee23f3a681c9fe1da2f4a1a2a6a43ad1cc10b3363d188f`

## 4.9.219 · Kirin 970 ARM64

Retain ENTRY_NOTAG for the 64-bit early CPU status. Keep DWC3 bottom-half setup with is_otg already disabled. Use the stable SCTP IPv4 route selection with vendor queue links, local Ceph debugfs ordering and guarded MSM scatterlist cleanup. Adapt blk-mq to the local context.
Reviewed the additional CMA path count reset.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.218-219.xz) SHA-256 `f76b7f61ef4c8b0b82d1ed2c6d5895d6e78282ba3ccddfcc7a8dc135e882e2db`

## 4.9.220 · Kirin 970 ARM64

Bound UFS interrupt rechecks and preserve Kirin timestamps. No upstream async clock-gating block here. Use the local SCSI request cleanup, raw IRQ lockdep guards and QRTR checks. ARM64 errata change is present. Keep local VMX initialization without absent L1TF setup. Defer absent SSBD, Intel microcode and objtool helpers and the nonmatching Qualcomm UFS quirk.
Reviewed Btrfs relocation bookkeeping and NFS direct I/O reference releases in the vendor contexts.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.219-220.xz) SHA-256 `fa6b8a57df143307dc895bf65a6e8ed70a9cb0e3e4dbba3a7a700fbec1b4168d`

### Cumulative review at 4.9.220

The 4.9.212 registration order puts device_add before device_init_wakeup.
On wakeup failure the registered device must be deleted before put_device.
Apply only the power_supply_core.c unwind hunk from
[4.9.337](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.336-337.xz).
The kernel version remains 4.9.220. Check for this prior fix at 4.9.337.
No charging policy or current limit is changed.

## 4.9.221 · Kirin 970 ARM64

Keep HiSilicon vmalloc hooks and existing overflow helpers. Check the new pgoff argument at both callers. Use chip_good for timeout and completion of the buffered write. Adapt the remoteproc vring index. Defer objtool changes because INSN_BUG and orc_dump.c are absent.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.220-221.xz) SHA-256 `61cb3c130a5d87c15c7ddebf10f44f696d914b1721eb82dfddb1a65e326ef8a9`

## 4.9.222 · Kirin 970 ARM64

All 21 paths apply directly. Checked EXT4_IGET_SPECIAL, the verity hash_start field and SELinux netlink permission handling against the local APIs.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.221-222.xz) SHA-256 `4777f1feb0ca4dcb0046d9d1b74a54b690940fd148fd232d90a7fc8cc90cd4e2`

## 4.9.223 · Kirin 970 ARM64

Use ieee80211_is_any_nullfunc for all three RX cases including the local QoS-only duplicate check. Keep the local stmmac clock interface and use the same PTP rate as the addend calculation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.222-223.xz) SHA-256 `06653855ab254b54ab9b4550696196fb5b0b8a86bb34b86cda4a39fd19612ecd`

## 4.9.224 · Kirin 970 ARM64

Keep randomized layout macros and pair rawmidi buffer references on normal and fault exits under the local IRQ and realloc locks. Restore idempotent blktrace enable with the queue mutex. Check IPv6 net arguments including SCTP and the WireGuard 4.9.224 switch, and both CIPSO category paths. Skip the absent objtool CFI model.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.223-224.xz) SHA-256 `331c53df89aaeea78b4112736513820ff804d6848d06c3dfbfd8a3dfc14577f5`

## 4.9.225 · Kirin 970 ARM64

Check L2TP netlink tunnel references, UAPI debug flags and socket overhead declarations. Confirm the ARM64 kexec end address and Alienware output lifetime. Keep the custom standalone plugin recipes without the absent upstream HOST_EXTRACXXFLAGS warning override.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.224-225.xz) SHA-256 `de4c12381cc60f3ea53eb6283ced15fe326b8ade1cea5e199435580fd87c3dc4`

## 4.9.226 · Kirin 970 ARM64

Keep the local mlx5 timeout cleanup and release canceled queued commands. Enqueue the cachefiles monitor under work_lock without duplicating the existing retrieval put. Restore GFS2 allowed initialization with the capability check. The local xpad driver lacks the required init packet table and matching device IDs, so defer that change.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.225-226.xz) SHA-256 `d9999fc1b15910c517513111e93569aaeb816cd7a59c7376f958e5ccc48d65ac`

## 4.9.227 · Kirin 970 ARM64

Pair the local UFS runtime PM get with put on UPIU, DMA mapping and Hibern8 exit failures. Unmap only after a successful map. This driver has no matching ufshcd_hold/release. Adapt Telit DTR and option masks, add the L2TP datagram prerequisite, and retain the local uprobe barrier. Defer the x86 SRBDS group, CPU stepping infrastructure, sysfs and associated docs missing prerequisites on this ARM64 tree.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.226-227.xz) SHA-256 `e6f35a145abf767faeb3b9489b8b3ee7a9d843917b199316d65ac5f43401c2d9`

## 4.9.228 · Kirin 970 ARM64

Pair x86 jiffies with its linker alias. Defer missing x86 speculation infrastructure and the absent EVM portable-signature path. Preserve Huawei USB audio wakeup and system suspend counters. Retain the block queue RCU ordering, GTT readback, talitos selection and kvaser command changes. Omit the SLUB kobject_put addition already reverted by Linux 4.9.254 (patch-4.9.253-254.xz, mm/slub.c only): the release callback can free the cache before caller cleanup.
Pass NULL for the vendor target_vma in both huge page unmap paths, matching the existing migration callers.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.227-228.xz) SHA-256 `1d37bfa66495955853e0c2ff99bc5c679893d251852fd569b04cc9b598cbddcc`

## 4.9.229 · Kirin 970 ARM64

Check the PowerPC memory limit, NFS direct I/O references, kprobe busy marker and socket TX queue reset. Keep the composite gadget default alt 0 wrapper. Skip absent Aardvark and R-Car PCI hosts and defer the paired DWC2 UDC registration move because this tree lacks the corresponding control request cleanup. Keep its independent L0 wakeup change.
The vendor kernel/kprobes.c has a truncated duplicate prefix and raw line numbers before a second source copy. Use the Linux 4.9.229 file, restoring the optimizer lock change on the live implementation and matching the probe reuse return path. Verified separately with CONFIG_KPROBES enabled.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.228-229.xz) SHA-256 `d04a8ad764898831b90db4e54cb8e3213b7f4d312af9ded1e04826a93d04d6bc`

## 4.9.230 · Kirin 970 ARM64

Free both local USB test allocations and keep swap preload within GFP_RECLAIM_MASK. Preserve the Huawei SLUB debug loop and include the matching pointer correction from Linux 4.9.236 (patch-4.9.235-236.xz, mm/slub.c only). Pass the caller freelist by address to isolate a corrupted chain before stage two.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.229-230.xz) SHA-256 `0d2292ec8c4b5a5391bdd21ba5e5a930870523a6e79e181a6e3f3065b0ad4bef`

## 4.9.231 · Kirin 970 ARM64

Keep the MPTCP socket reset while using cgroup_sk_clone. Drop the previous L2TP destination before transmit and retain ICMP fields in the local flow setup. Pair EG95 QMI interface 4 with the local option blacklist, add the GM500 IDs and retain partial drain handling. Defer the x86 cache bits assignment as the local cpuinfo_x86 lacks that field.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.230-231.xz) SHA-256 `7b0668ce1bede7d632d3cc7737ca7446f84fb9adc5489819dea8721a81223a2e`

## 4.9.232 · Kirin 970 ARM64

Apply virtual console bounds with zeroed allocation and local error returns. Validate TCP tail loss probe state against both send and ACK paths and retire the temporary NFS inode reference workaround now that direct I/O ends before request release. Preserve the ARM64 task flag checks.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.231-232.xz) SHA-256 `2a397079afe646be17d393621116fd32b9bdf90a791b7807751662bd974e5fec`

## 4.9.233 · Kirin 970 ARM64

Reject Binder self-targets via vendor reference cleanup and reject a context manager's own descriptor acquisition under its mutex. Retain Android mount-aware xattr permission checks and retry delegations outside the inode lock. Match the new zonelist and per-CPU random interfaces to boot, hotplug and HiSilicon timer paths. Keep the existing F2FS bounds check and cryptouser types include. Review HCI lengths, 9p callbacks, Intel IOMMU masks and ASMedia ASPM independently. Defer Xen netfront module queue and DWC2 late UDC error cleanup because their prerequisite paths are absent.

Kprobe dependency exception in kernel/kprobes.c only. [0cb2f1372baa](https://github.com/torvalds/linux/commit/0cb2f1372baa60af8456388a574af6133edd7d80) adds ftrace cleanup. Include the enabled and already-gone guards from 4.9.238 ([3031313eb3d5](https://github.com/torvalds/linux/commit/3031313eb3d549b7ad6f9fbcc52ba04412e3eb9e), [b0399092cceb](https://github.com/torvalds/linux/commit/b0399092ccebd9feef68d4ceb8d6219a8c0caa05)). As in [0c76ef3f26d5](https://github.com/torvalds/linux/commit/0c76ef3f26d5ef2ac2c21b47e7620cff35809fbb), disarm before setting GONE because kprobe_disabled() includes that flag. This avoids duplicate teardown without skipping an enabled probe. Reconcile this path when porting 4.9.238. Increment SHA-256 `12b972feaa44bc4113e0191f65cd35dc6a20371b07686c4c6cd09773e1125a2e`.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.232-233.xz) SHA-256 `44d30911217c12f670f5ef8e94c8a7bbfcda068c4bcd500dcddc91595904aecf`

## 4.9.234 · Kirin 970 ARM64

Check ext4 directory matches and deletions against the supplied buffers, preserving the existing bool matching path. Carry the block split fallback, PCP count clamp and postcore watermark initialization. Pair FEC runtime PM cleanup with the vendor probe paths before regulator shutdown. The local Micron UFS ID already exists. Defer the low-power delay quirk as this controller has no UFS rail-mode consumer.

Epoll dependency exception in fs/eventpoll.c only. [a9ed4a6560b8](https://github.com/torvalds/linux/commit/a9ed4a6560b8562b7e2e2bed9527e88001f7b682) retains temporary reverse-check entries. Take the [77f4689de17c](https://github.com/torvalds/linux/commit/77f4689de17c0887775bb77896f4cc11a39bf848) hunk from 4.9.236 to use get_file_rcu() on the nested path. A file with zero references is already closing and must stay off the list. Leave direct descriptors and the common fput() cleanup intact. Recognize this hunk as present at 4.9.236. Increment SHA-256 `e5a1a14d6033cd4b638861427c4232e2e6349f3bd8c744737f726cf6878a9852`.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.233-234.xz) SHA-256 `801226104398f961c9e44498f469e7eb418940bb49e5fa66d4b07e97f58eab28`

## 4.9.235 · Kirin 970 ARM64

Keep HiSilicon UFS interrupt timestamps while skipping empty status and bounding retries. There is no matching local ufshcd_hold clock-gating path. Keep the PL011 vendor setup, clear failed registrations and retain console helpers at runtime. Balance connector PM references in the local non-polling variants. Review the suspend barrier, writeback queue locking and trace signature. The overflow helpers and dm-table parameter rename are already present.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.234-235.xz) SHA-256 `c43e41f561a06cab2b8f79fb5f9e91aacaf2031956041efebd7cd300ec597cc5`

## 4.9.236 · Kirin 970 ARM64

Keep the stack-based EL2 context intact on deferred entry. Restore the vCPU flag used by offsets and reset, the missing bnxt link mutex and its users, and both sides of Btrfs FIEMAP caching. Adapt VFIO memory locking to the local PCI code, retain zram compression and the local Digi model. The epoll and SLUB fixes are already present.

保留本地 EL2 栈布局，补齐 vCPU 状态、bnxt 链路锁和 Btrfs FIEMAP 缓存依赖。沿用本地 zram 压缩路径。epoll 和 SLUB 修复已提前合入。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.235-236.xz) SHA-256 `e5a1a14d6033cd4b638861427c4232e2e6349f3bd8c744737f726cf6878a9852`

## 4.9.237 · Kirin 970 ARM64

Preserve the existing option driver interface-7 reservation and the four-argument NFS recall error callback. Check USB endpoint reset ordering, LPM cleanup, framebuffer scrollback removal and the GCC 10 counter format. Drop unused PSCI includes from the optional EL2 switch after the 4.9.236 uaccess import. The compiled EL2 instructions and exception-table relocations match the previous build.

保留本地串口接口预留和 NFS 错误处理签名。检查 USB 端点重置与省电恢复，消除可选 KVM 路径中的 PSCI 宏重定义。EL2 指令和重定位与上一版一致。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.236-237.xz) SHA-256 `2e9951149f2fdd6bbedc10fbcc216f22d75986922cb3fb2826b0a0416afb011f`

## 4.9.238 · Kirin 970 ARM64

Keep the existing kprobe teardown guards and disarm-before-GONE ordering. Use the full zeroed olduname snapshot with the local syscall wrapper, check UCMA sizes before taking a context, mask reply ECN and use the local objtool ignore representation. Restore the CFI retry variable assignment and the local retry constant, and pair ATM LEC with its missing nospec include and checked device lookup. No matching x86 MDS helpers or kvm_mmu_set_spte trace event exist in this tree.

保留提前合入的探针释放顺序，补齐 CFI 旧重试分支和 ATM 设备索引依赖。上游 x86 MDS 辅助函数及 KVM SPTE 追踪事件在本树中不存在，未引入无关子系统。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.237-238.xz) SHA-256 `12b972feaa44bc4113e0191f65cd35dc6a20371b07686c4c6cd09773e1125a2e`

## 4.9.239 · Kirin 970 ARM64

Keep both HiSilicon memory headers next to the khugepaged dependency. Apply the epoll generation and rollback changes on top of the existing file-reference fix. Deliver the final NCM datagram before honoring the terminator. For the optional networking objects use this tree's IPv6 fragment types, complete the bonding nesting state used by detach and compare six-byte MAC fields without requiring padding.

保留海思内存依赖，在既有引用修正上更新 epoll 的遍历与回滚。验证 NCM 末帧交付。可选网络配置沿用本地 IPv6 分片定义，补齐 bonding 嵌套状态并按六字节比较地址。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.238-239.xz) SHA-256 `a7c33f74931a9212cd0c59c07c03f58ad6a4c419565a58837249946f3e1f1f06`

## 4.9.240 · Kirin 970 ARM64

Use the local option driver tables for the Telit FT980-KS and Cellient MPL200 interfaces. The USBTV probe lacks the earlier USB hold. On audio setup failure, hold V4L2 through video teardown and USB cleanup, then leave final disposal to its release callback. Check the Bluetooth completion paths, optional L2CAP filter and both BT_HS configurations.

The 4.9.236–240 review covered the pre-applied epoll, SLUB and kprobe changes. In a userspace model of the NCM receive path, delivery of 320 valid transfers improved from 1,120 to 1,440 out of 1,440 frames at 4.9.239. This covers USB networking. FunctionFS was unchanged. The branch remains untested on hardware.

沿用本地串口接口表。USBTV 的音频初始化失败时，持有 V4L2 引用直到视频与 USB 清理完成，最终释放交由原回调。核对蓝牙完成通知、可选 L2CAP 过滤器和 BT_HS 开关。

本轮复核提前合入的 epoll、SLUB 和 kprobe 改动。USB 网络共享 NCM 接收函数在用户态模拟的 320 组合法输入中，从交付 1,120 帧改善为 4.9.239 起交付全部 1,440 帧。FunctionFS 未改动，尚未进行硬件验证。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.239-240.xz) SHA-256 `3d338a15ec58d32fae9ef81b29c8b8bc82303bdb0f5ccb7d23f99c6859d77fb6`

## 4.9.241 · Kirin 970 ARM64

Apply the regulator constraints before resolving the supply. Retry a deferred voltage check once for a named supply, reusing one allocation. Balance early supply acquisition on registration errors and link it after device_add. Reuse the HiSilicon NCM table for separate SS and SS+ copies. Keep IPVS's invalid-command fallback alongside the new length check to avoid a GCC 13 uninitialized return.

The x86 KVM NX recovery routine and the NVMe target rearm site in nvmet_start_ctrl are absent here. The local timer start already checks KATO. The supplementary ARM64 build covers 232 objects. Extracted NCM functions passed 10 speed combinations, 160 queue checks and 10 allocation failures. Hardware behavior remains untested.

先应用稳压器约束。具名供电因电压探测延迟时复用原对象重试一次，注册失败会撤销提前取得的供电引用。沿用海思 NCM 表，为 SS 和 SS+ 分别分配描述符。IPVS 保留非法命令的兜底返回值和新增长度检查。

本树没有对应的 x86 KVM NX 恢复函数和 NVMe 控制器启动时的定时器重设语句，本地定时器启动已有 KATO 判断。另编译 232 个 ARM64 对象，用户态提取 NCM 函数验证 10 组速率、160 组队列和 10 处分配失败。尚未实机验证。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.240-241.xz) SHA-256 `187d872372c261648fd1b63007183ab1d63a938423e24c701665f04dfa636848`

## 4.9.242 · Kirin 970 ARM64

Use the existing split fscrypt headers, ioctl wrappers and EEXIST behavior. Keep the vendor filesystem checks and update six ext4 and F2FS cross-policy paths to EXDEV. Retain F2FS checkpoint diagnostics. Reuse dwc3_core_exit after successful core initialization, respecting the local OTG step and single ULPI cleanup. Map four Telit IDs to local interface masks and check the 9p Unix address before measuring it.

The extra ARM64 builds cover KVM, NUMA and both fscrypt consumers. Check CP14 table indices and the 12-digit automatic Git suffix. The optional Ceph and ath10k sources still have older API gaps. Only their isolated disconnect and VHT rate functions were exercised in userspace.

本树已经拆分 fscrypt 头文件，两个文件系统已使用新接口。保留厂商检查，在 ext4 与 F2FS 的六处跨策略操作中返回 EXDEV。保留 F2FS 检查点循环诊断。DWC3 复用已有的退出函数，按初始化阶段回收 OTG、PHY 和 ULPI。四个 Telit 设备沿用本地接口表，9p 先检查地址。

额外编译 ARM64 KVM、NUMA 与两个文件系统，核对 CP14 映射和 12 位 Git 自动后缀。可选的 Ceph 和 ath10k 仍存在旧接口差异，仅在用户态单独验证断开清理和 VHT 速率函数。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.241-242.xz) SHA-256 `36d318d5aa57cb26f07a34542aac3b4e55ba04a97c072f02652f2a75b9411ad1`

## 4.9.243 · Kirin 970 ARM64

Limit powercap energy_uj to the owner. The normal Kirin configuration leaves POWERCAP off. In an additional ARM64 build, verify the mode assignment in powercap_sys.o, changing read-only 0444 to 0400 and reset-capable 0644 to 0600. The Huawei charging controls and the build configuration are unchanged.

powercap 的 energy_uj 仅允许所有者访问。麒麟正式配置保持关闭 POWERCAP。单独启用并编译后，检查 ARM64 对象中的赋值指令，确认只读模式由 0444 改为 0400，支持重置的模式由 0644 改为 0600。华为充电控制与正式配置均未变动。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.242-243.xz) SHA-256 `5b72b47139af5c591f3e93360e7dec7e9649fcffa141ccccb68cdd920e8fe7be`

## 4.9.244 · Kirin 970 ARM64

Defer all unresolved named pass-through supplies. On ext4 mount failure put the initialized kobject and wait for its release on both the registration and quota error paths. Test inline truncate, XFS rmap ordering and pNFS lock cleanup. Clear unowned pinctrl names on partial allocation failure and reset perf address-space selection for each filter. Preserve rejection of excluded kernel addresses.

Apply the receive window clamp to both TCP and MPTCP. Complete the mac80211 tailroom conversion on cloned buffers. Widen PEAK USB arithmetic before shifting or subtracting 32-bit timestamps. Keep the private Xen common EOI bit between RX and TX so both masks fit the arm64 LL/SC immediate constraint. Extra object builds and host models cover these paths. The inherited x86 CPU bugs file lacks the IB prctl implementation and still contains merge markers. Leave that off-target file untouched.

所有已命名但尚未解析的透传供电均延迟探测。ext4 注册和配额失败共用 kobject 引用归还与释放等待。检查行内截断、XFS 反向映射排序和 pNFS 解锁。pinctrl 分配失败时清空尚未接管的名称。perf 按条件重置地址空间，并在排除内核地址时返回错误。

常规 TCP 和 MPTCP 都遵守接收窗口上限。补齐 mac80211 克隆缓冲区处理，拓宽 PEAK USB 时间戳运算。Xen 内部共享中断位移到 RX 和 TX 之间，使两个组合掩码都能被 ARM64 指令编码。补编和宿主模拟覆盖这些路径。x86 旧文件缺少对应的 IB 控制逻辑并有历史合并标记，保留原状。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.243-244.xz) SHA-256 `5ff701c4b4f7042059cffc5756425b542f2469d88b80647b565b81fcee2a9502`

## 4.9.245 · Kirin 970 ARM64

Unwind the mac80211 pre-insertion station transitions. Publish the Sun keyboard reset state before queueing work, then wake and cancel it on disable. Give PCA9546 the same four-channel switch descriptor for ID and device-tree matching. Use the embedded i.MX clock notifier, retain the fallback without COMMON_CLK, guard shared IRQ register access and detach both callbacks even on failed resume. Check ACPI GED names and the x86 CLFLUSHOPT entry.

Apply the two independent 8xx accessed-bit corrections. Defer the 17 PowerPC entry and user-access flush paths and their parameter documentation together. This tree lacks the RFI flush infrastructure and security_features.h. Seven of the paths would apply mechanically, but would leave unresolved dependencies. Auxiliary ARM64 objects and host simulations do not establish hardware behavior.

回退 mac80211 插入前的站点状态。Sun 键盘先置复位状态再排队，禁用时唤醒并取消任务。统一 PCA9546 两种匹配方式的四通道配置。i.MX 用嵌入的时钟通知对象，保留无公共时钟框架时的兼容路径，限制共享中断访问，恢复失败时仍解除中断和时钟通知。

单独纳入 PowerPC 8xx 的两处页表访问位修正。本树缺少 RFI 刷新基础和 security_features.h，成组暂缓 17 个 PowerPC 入口和用户访问刷新路径及其参数文档，其中七项虽可直接应用却缺少其余依赖。补编和宿主模拟不代表真机结果。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.244-245.xz) SHA-256 `b34445c36d0be5ad8a25ffc1ccecdb1d9dc3c54d0188cf3264bef1e7110d70f7`

## 4.9.246 · Kirin 970 ARM64

Keep CPU-off free of printk and pick up the filesystem, CAN, SCTP and network fixes. Apply the ext4 index test alongside the vendor metadata checks. Correct the BNXT A2 page and propagate its read result. Free the mac80211 station under sta_mtx on every failed insertion, including allocation and duplicate checks before publication. Clean queues only after the corresponding publication path.

Skip the efivarfs eviction free that .247 reverses. Failed creation and list teardown already own these entries. Snow uses 64-bit PEAK time shifts, retries regulator voltage with one constraints allocation and propagates snd_ctl_add errors directly. Keep these equivalents. The TI ABB driver and the previously deferred PowerPC radix KUP header are absent. ARM64 build validation only.

纳入 CPU 下电、文件系统、CAN、SCTP 和网络改动。ext4 按本树的元数据检查调整索引判断。BNXT 改为读取 A2 第零页，保留读取错误。mac80211 在持有站点锁时统一释放插入失败的站点，覆盖分配失败和重复站点，按需要清理已经发布的队列。

efivarfs 的创建失败和卸载路径已有释放责任，跳过 .247 将撤销的驱逐释放。保留 PEAK 的 64 位移位、稳压器复用约束和声卡添加失败直接返回的实现。TI ABB 驱动和上期暂缓的 PowerPC KUP 头文件缺失。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.245-246.xz) SHA-256 `40f2a638571b5657f0ba226484cafd71045f1b4ec2fbbbef66c72b1e2e62fe21`

## 4.9.247 · Kirin 970 ARM64

Correct ARM64 PTE accessibility and huge-page fault ordering. Apply PCI attach, USB, storage and filesystem fixes. Drop the lookup reference when a regulator supplies itself and defer if the substitute is unavailable. Hold runtime PM across UFS shutdown and unwind a failed resume before the existing forced-shutdown exit. Retain the platform quiesce sequence.

Use free bit 15 alongside the Snow USB resume flag. Place the Btrfs single-profile check before stripe constraints. Keep the HDMI ELD and PCM lock changes together. The efivarfs eviction revert is already satisfied. This x86 tree lacks the user IBPB state. ARM64 build validation only.

修正 ARM64 页表可访问性和大页缺页处理顺序，纳入 PCI、USB、存储和文件系统改动。稳压器自引用时归还查找引用，替代设备不可用时延后探测。UFS 关机持有运行时电源引用，恢复失败时归还引用，保留平台原有的停队列顺序和强制退出路径。

USB 新标志使用空闲的第 15 位，保留本树的恢复标志。Btrfs 在条带约束前检查单一配置，保留 HDMI 的 ELD 和 PCM 锁改动。efivarfs 已符合撤销后的状态，旧 x86 分支缺少用户 IBPB 状态。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.246-247.xz) SHA-256 `e9c70e8b5bc05903ab3e32a9d44a7469d869c526961603fba226291566edfe9c`

## 4.9.248 · Kirin 970 ARM64

Take SPI resource management and queue teardown, i.MX arbitration handling, trace instance, TTY, network, filesystem and audio fixes. Hold the FunctionFS endpoint lock through the snapshot only. Accept the two descriptor sizes validated by this tree and check for an absent slot. Keep the Huawei gadget interface.

Initialize the bond slave kobject on allocation and publish it only when device setup is complete. A failed sysfs entry removes the directory without dropping the caller's reference. Release AD storage with the last reference, independently of the parent or the separate notification work. Keep QSPI IRQ data managed until IRQ removal, initialize cookies and completions first, reject a missing MSPI resource and unregister the master before shutdown.

Adapt the controller and serial ID tables, keeping Snow's existing masks. The Fibocom IoT entry targeted by a comment change and the tools copy of the x86 instruction header are absent. ARM64 build validation only.

纳入 SPI 资源与队列回收、i.MX 仲裁、跟踪实例、TTY、网络、文件系统与音频改动。FunctionFS 仅在锁内读取端点快照，检查空指针与两种有效长度，锁外复制给调用方。保留华为设备接口。

绑定网络接口的对象在分配时初始化，完成设备设置后再发布。创建文件失败只撤下目录，外层完成回滚后归还引用。最后一个引用释放聚合状态，不再依赖父对象或独立的通知任务。QSPI 的中断数据与设备一起管理，先初始化中断参数和完成量。缺少必需的 MSPI 资源时报错，关闭硬件前先注销控制器。

按本树表项适配手柄和串口 ID，保留现有掩码。缺少仅需修改注释的 Fibocom 物联网条目和工具目录的 x86 指令头文件。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.247-248.xz) SHA-256 `d2863606963dcd0a2cd3a4a7ce0203b1723db43c61401c5da8b18bbed4a4d056`

## 4.9.249 · Kirin 970 ARM64

Port the ARM KVM, SPI, input, USB, TCP, filesystem and sound fixes. Keep the existing ACM tables, separate machine-word serial masks with bounds checks, and the locked Btrfs end-of-scan sentinel. Check OSS sizes before rounding. Validate a window-limited sender even without a new packet, retaining the optional MPTCP callback.

Use the shared FunctionFS descriptor slot for both SuperSpeed rates and clear its alias on unbind. Report RNDIS rates as unsigned values. Give MIDI its own SuperSpeedPlus copy with the HiSilicon companion descriptors and 1024-byte packets, and free all copies on failure.

Adapt Snow's enabled PL022 driver to managed master allocation and one explicit registration pair. Unregister before releasing the IRQ, DMA, tasklet or clock, avoiding register access if the HiSilicon clock cannot be enabled. Preserve the other boards' runtime PM pairing.

Also take only the SPI allocation ownership fix from Linux 4.9.271 (spi.c and spi.h), with a clarified field comment. When allocation and registration are both managed, devres detaches both records before invoking either callback. Looking up the allocation then would drop a reference twice. Check the owner's flag instead. ARM64 build checks only.

合入 ARM KVM、SPI、输入、USB、TCP、文件系统和音频修复。保留现有 ACM 描述符、分别做位宽检查的串口掩码和锁内的 Btrfs 扫描结束标记。OSS 先检查周期大小再取整。发送受拥塞窗口限制时即使未发包也做校验，并保留 MPTCP 可选回调。

FunctionFS 的两种超高速使用同一槽位，解绑时清除别名。RNDIS 使用无符号速率。华为 MIDI 单独复制含伴随描述符的 1024 字节超高速表给 SSP，失败时统一清理。

适配本机启用的 PL022，托管分配控制器，只显式注册和注销一次。先注销再释放中断、DMA、延后任务与时钟。海思时钟未能开启时跳过寄存器复位，保留其他平台的运行时电源管理配对。

另从 Linux 4.9.271 只引入 SPI 分配归属修复，涉及 spi.c 和 spi.h，并澄清字段注释。分配和注册同时托管时，执行回调之前两条记录都已摘下。此时再搜索分配记录会重复归还引用，改用持久标记。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.248-249.xz) SHA-256 `8e11914e8678a336039b4da4747c0ffd2b7f46eb4d2ed2aa19ec592293e45250`

## 4.9.250 · Kirin 970 ARM64

Take Linux 4.9.250 bus, networking, driver, filesystem and userspace header updates. Keep the vendor module loader hooks. Issue KOBJ_ADD only after module initialization and the LIVE notification. Set GOING at bug_cleanup before undoing module metadata.

Check Xenbus watch filters with the updated callback signatures, the new pending count and backend event coalescing. Restore the IPv6 peer on a failed route lookup. Reevaluate the L2TP peer family and check the userspace socket state under the socket lock. Use wide quota offsets and validate the USB audio alternate setting before access.

Adapt the Realtek coefficient sequence for ALC236 and ALC256 and add the Dell ALC299 microphone pin chain. The ALC289 codec and the quirk targeted by its one-line change are both absent. Do not register a new codec. ARM64 build validation only.

移植 Linux 4.9.250 总线、网络、驱动、文件系统和用户空间头文件改动。保留华为模块加载路径，初始化完成并通知 LIVE 后再发送 KOBJ_ADD。在 bug_cleanup 设置 GOING，再回收模块元数据。

核对 Xenbus 过滤回调、待处理计数和后端事件合并。IPv6 路由查找失败时恢复原对端，L2TP 发送时重新判断地址类型，并在锁内核对用户套接字状态。配额计算先扩宽偏移，USB 音频访问备用配置前检查接口和数量。

适配 ALC236 与 ALC256 系数顺序，为已有的 ALC299 接入戴尔麦克风引脚修复。本树缺少 ALC289 编解码器和对应的旧匹配项，未新增该型号。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.249-250.xz) SHA-256 `a644d2deb135476ec25dd8b257797893a13a9ecbbc0adf998b04bd67515c8b7f`

## 4.9.251 · Kirin 970 ARM64

Port Linux 4.9.251 USB, network, driver and core updates. Take the UDC read lock, preserve the existing reverse configfs unbind order and use the SuperSpeedPlus cap. Restore periodic endpoint interval checks after selecting each U1 and U2 timeout, before conversion to hub units. Add the M5710 interface match beside the local Fibocom block.

Keep the vendor IPv4 mark expression and apply IPTOS_RT_MASK. Update all four RED callers with Scell_log, bound UAC2 packet sizes by speed and select CRC32 for NCM and EEM. The local x86 pud_free_pmd_page only reports pud_none and never frees a page. No destructor applies there. ARM64 build checks only.

移植 Linux 4.9.251 的 USB、网络、驱动和核心更新。读取 UDC 名称时加锁，保留原有 configfs 逆序解绑，更新最高速度。先决定 U1 和 U2 超时，再按纳秒比较周期端点的服务间隔，最后转换为集线器单位。在本树 Fibocom 表项后加入 M5710 匹配。

保留本树 IPv4 标记判断，改用 IPTOS_RT_MASK。同步四处 RED 调用的 Scell_log 参数，按速度限制 UAC2 包长，为 NCM 和 EEM 选择 CRC32。x86 的 pud_free_pmd_page 只判断 pud_none，没有对应的页释放操作，保留原实现。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.250-251.xz) SHA-256 `5bbb614df6be2197b9b9761ffe861d8f52fb287c4fae0ce0105924983bdb4868`

## 4.9.252 · Kirin 970 ARM64

Port Linux 4.9.252 with the ARM64 PMU guard, partition lifetime changes, XCOPY session and LUN references, network, DMA, SPI, UBIFS and driver updates. Match the new sense codes across the target headers and transport. Carry IPv4 DF information into the tunnel MTU check.

Apply the partial checksum trim check in include/linux/skbuff.h. This tree uses an inline pskb_trim_rcsum with no slow helper in net/core/skbuff.c. Reject a checksum field outside the retained linear data while keeping the existing CHECKSUM_COMPLETE behavior. Extend linker text patterns without dropping Huawei CFI, CFC or ftrace sections. ARM64 build checks only.

移植 Linux 4.9.252 的 ARM64 PMU 判断、分区引用、XCOPY 会话与 LUN 引用，以及网络、DMA、SPI、UBIFS 和驱动更新。核对目标端错误码和传输层映射。隧道检查 MTU 前合并 IPv4 DF 标志。

本树没有 net/core/skbuff.c 中的慢路径函数。在 include/linux/skbuff.h 的内联 pskb_trim_rcsum 中检查部分校验和字段是否仍在线性数据内，保留原有完整校验和处理。扩展链接脚本的代码段匹配，同时保留华为 CFI、CFC 和 ftrace。仅做 ARM64 构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.251-252.xz) SHA-256 `ae8ebc3a2a2b817b24f35cdbfa7ebf25d367c2786b2a01ba227a7d7cb90d82de`

## 4.9.253 · Kirin 970 ARM64

Port Linux 4.9.253 driver, network, filesystem, memory management and architecture updates. Check the force-feedback flush hook, NCM alignment, RNDIS query size, ext4 rename rollback, NFS activity and audit name locking.

Share ACPI bus ID cleanup between device removal and registration failure. Drop the reservation under the same mutex, unlink the last owner before freeing it, and free a never-published allocation separately. Reconcile this local change when moving to per-device instance IDs.

Bring forward only the two TIPC hunks from Linux 4.9.278 so the transmit path checks for an empty queue, fetches the first header and then reads its importance. The unadjusted .253 order triggers a new compiler warning on the optional TIPC build. ARM64 build checks only.

移植 Linux 4.9.253 的驱动、网络、文件系统、内存管理和架构更新。核对力反馈清理、NCM 对齐、RNDIS 查询长度、ext4 重命名回滚、NFS 活跃引用和审计名称锁。

ACPI 设备删除和注册失败共用总线 ID 回收逻辑，在同一互斥锁下归还引用，末次先摘链再释放。尚未入链的分配单独回收。后续引入按设备分配实例 ID 时需要重新核对这处改动。

只提前移入 Linux 4.9.278 的两段 TIPC 修正。发送前先检查空队列，再取包头和优先级，消除原 .253 补丁在补充配置下引入的编译警告。仅做 ARM64 构建检查。

[Linux 4.9.278 TIPC](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.277-278.xz) SHA-256 cf1ca257cc9a33b111fc3fb38d31d7ad4bd6f8201a442b5ce488494da4f20001

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.252-253.xz) SHA-256 `c23d881ea49b3c6838c031512260fea98e15b31221ac69cc39f8375bd2fbc284`

## 4.9.254 · Kirin 970 ARM64

Port Linux 4.9.254. Derive the UFS reset LUN from the SCSI device even on the Huawei multiqueue path. Check the UDC soft-connect mutex, xHCI write barrier, EHCI restart and device-mapper parsing. Keep the existing SLUB failure path. Restore the missing upstream OSS index helper before checking the MIDI lookup result.

Keep the upstream ARM64 GCC minimum. Use Ubuntu 24.04 AArch64 GCC 13 for this branch and recompile the parent with the same toolchain on transition. The strict 4.9.253 trial promoted 163 existing diagnostics in 53 objects to errors. Restrict retries to the recorded object, source, category, message and count. Preserve diagnostics and the original Kconfig. See ci/stable-process.md for the checks. Build validation only.

移植 Linux 4.9.254。华为单队列和多队列 UFS 复位都从 SCSI 设备取得逻辑单元号。核对 UDC 软连接互斥、xHCI 写屏障、EHCI 启动与设备映射参数，保留已有的 SLUB 错误处理。先补齐上游 OSS 索引检查辅助函数，再检查 MIDI 查询返回值。

保留上游 ARM64 编译器最低版本要求。实验分支改用 Ubuntu 24.04 的 AArch64 GCC 13，切换时在同一环境重编父提交。4.9.253 严格试编时 53 个目标的 163 条既有诊断被当成错误，重试按目标、源码、类别、消息和次数逐项匹配。保留诊断和原设备配置。检查方法见 ci/stable-process.md。只做构建验证。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.253-254.xz) SHA-256 `d95d95d24552eeafd5eb5459a7aec399b360b0cdc95724c77345dd1fdb063ce3`

## 4.9.255 · Kirin 970 ARM64

Port Linux 4.9.255. Merge the native and compat futex entry points, preserve both Huawei scheduler exit hooks, and drop the removed PF_EXITPIDONE term in the Dubai and UID liveness checks. Both paths still test PF_EXITING and PF_SIGNALED. Keep the local QMI device roster and add the Cinterion DTR quirk.

The original .255 PI owner test assigns FUTEX_STATE_DEAD even when an owner is still exiting. Compare the state instead, keep a reference for -EBUSY, and clear the local waiter pointer before the next lock attempt. This takes only the state and busy-result semantics referenced below. The full exit-race revalidation remains for the later series. Reconcile these hunks on reaching those patches.

移植 Linux 4.9.255。合并原生与兼容 futex 入口，保留华为两处调度退出回调。Dubai 与 UID 存活检查移除已废弃的 PF_EXITPIDONE 项，仍检查 PF_EXITING 与 PF_SIGNALED。保留本树 QMI 设备表，加入 Cinterion 的 DTR 规则。

原增量用赋值改写了仍在退出的持锁任务状态。改为比较状态，遇到 -EBUSY 保留引用供等待路径释放，并在下一轮加锁前清空本地等待指针。仅提前采用下列补丁的状态判定和忙返回值语义。后续移植到对应版本时，需一起复核完整的退出竞态重检逻辑。

- [4.9.258](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.257-258.xz) SHA-256 `c68cda84b7f54f92941c1498f9f5af764bd7b0b73eb739a042b83b6a5e1d0156`
- [4.9.259](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.258-259.xz) SHA-256 `d035212ea28393ff86dd8ba5caa2911a9fecfcd1330e39dd9427b5a56aa1592b`

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.254-255.xz) SHA-256 `50bb5a79ea2cc5f1ad4900d47133f5270fa19440533db9ace0410ecc503e7a1a`

## 4.9.256 · Kirin 970 ARM64

Port Linux 4.9.256. This upstream increment changes only SUBLEVEL. Bring the version-header fix from the next increment forward by one release. Keep the real 4.9.256 release string and pin LINUX_VERSION_CODE to 264703. Without this fix consumers see 4.10.0. Leave the KERNEL_VERSION macro and all unrelated Makefile hunks unchanged. Reconcile the header hunk in .257.

移植 Linux 4.9.256。原增量只更新 SUBLEVEL。提前采用下一版的版本头修正，保留真实 4.9.256 发布字符串，将 LINUX_VERSION_CODE 固定为 264703，避免驱动误判为 4.10.0。保留 KERNEL_VERSION 宏，其他构建改动交给 .257。

Version header only · [4.9.257](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.256-257.xz) SHA-256 `bf8828f7453ea876036673f034b9cf1fbe012606bfb0009ff4128e9208115f93`

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.255-256.xz) SHA-256 `439fbca6fad693f94cddf5ad66a4c9f94603a8b2655a355bc8f512ff73fe23bc`

## 4.9.257 · Kirin 970 ARM64

Port Linux 4.9.257. Retain the .256 version header cap, move the retpoline compiler option to x86 and carry the paired futex and rtmutex changes. Keep the .255 PI owner busy reference and the cleared retry pointer. Build the generic ELF dump stubs inline. Merge the new xpad products and vendor entries without replacing Huawei's table. Preserve EXS82 and use the local option driver's reserved-interface records for MV31 MBIM (3) and RMNET (0).

移植 Linux 4.9.257。沿用 .256 的版本头上限，将 retpoline 编译选项限定到 x86。同步移植 futex 与 rtmutex，保留 .255 的忙引用和重试前清空指针逻辑。通用 ELF 转储桩改为内联。按现有表补充 xpad 型号与厂商项，保留 EXS82，按旧版 option 驱动的接口表分别为 MV31 MBIM 和 RMNET 保留接口 3 和 0。
The supplemental ARM64 build caught an uninitialized deboost flag. Propagate PI wake errors without releasing the hash bucket twice or reporting a successful handoff. Do not write the user word on an injected fault. Keep the previous caller contract until .260 changes both sides.

补充编译检出 deboost 未初始化。唤醒失败时返回实际错误并将桶锁留给调用方释放，注入的访问错误不再写用户字。到 .260 时按新版调用约定同步调整。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.256-257.xz) SHA-256 `bf8828f7453ea876036673f034b9cf1fbe012606bfb0009ff4128e9208115f93`

## 4.9.258 · Kirin 970 ARM64

Port Linux 4.9.258. Keep the .255 busy-owner reference contract by bringing forward only the .259 handle_exit_race busy result. Reload the futex word for a missing or dead owner. Filter xattrs before reading through the local VFS signature. Require actual -pg instrumentation before switching off the recordmcount postprocessor. Keep the local tracing defaults. The DWC3 ULPI file and busy loop are absent in this tree.

移植 Linux 4.9.258。仅提前采用 .259 的忙状态返回值，保留退出中属主的引用。属主已退出或不存在时重新读取 futex 值。按本地 VFS 接口先过滤再读扩展属性。仅在实际启用 -pg 且编译器生成记录时停用 recordmcount 后处理，保留现有跟踪默认值。此树缺少对应的 DWC3 ULPI 文件和轮询函数。

Busy-result hunk only · [4.9.259](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.258-259.xz) SHA-256 `d035212ea28393ff86dd8ba5caa2911a9fecfcd1330e39dd9427b5a56aa1592b`

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.257-258.xz) SHA-256 `c68cda84b7f54f92941c1498f9f5af764bd7b0b73eb739a042b83b6a5e1d0156`

## 4.9.259 · Kirin 970 ARM64

Port Linux 4.9.259. Reconcile the earlier PI busy return and move owner-death handling after newtid is assembled. Take the ARM64 MMU instruction barrier and the paired ICMP changes. Use the existing option table for P685M interfaces 3 and 4. Retain the PowerA addition. Neither the AXP20x regulator driver nor the x86 i8042 forcemux table exists here. Do not attach the duplicate upstream DMI initializer to a different quirk.

移植 Linux 4.9.259。衔接上一版的 PI 忙状态，在组装 newtid 后处理属主退出标记。纳入 ARM64 MMU 指令屏障与配套 ICMP 改动。按旧版 option 表为 P685M 保留接口 3、4，补入 PowerA 型号。本树缺少对应的 AXP20x 稳压器驱动和 x86 i8042 forcemux 表，不将上游重复的 DMI 初始化项移到其他表。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.258-259.xz) SHA-256 `d035212ea28393ff86dd8ba5caa2911a9fecfcd1330e39dd9427b5a56aa1592b`

## 4.9.260 · Kirin 970 ARM64

Port Linux 4.9.260. Switch both PI wake and its caller to the new lock handoff, keeping the access check before the user write. Carry the ARM64 atomic constraints. Read the atomic compaction counter when snapshotting zsmalloc, keeping the vendor zram statistics and writeback attributes. Keep Huawei's host-tool guard when querying libcrypto. Check iSCSI netlink permission at the receiver entrance so a denied message never enters the multicast reply path with an unset group.

移植 Linux 4.9.260。同步切换 PI 唤醒和调用方的锁交接，保留用户写入前的访问检查。更新 ARM64 原子操作约束。读取 zsmalloc 统计快照时采用原子访问，保留华为 zram 统计和回写属性。查询 libcrypto 时保留华为的构建工具条件。将 iSCSI 权限检查移至接收入口，避免拒绝消息进入组号未赋值的组播回复路径。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.259-260.xz) SHA-256 `f37d636e1013f94bed74cce04af3d65930dc3c947547fd9e4c00c4aa650cc562`

## 4.9.261 · Kirin 970 ARM64

Port Linux 4.9.261. Insert the 88SE9215 DMA alias after 91a0 in the vendor PCI table without importing unrelated devices. Include the device-mapper queue iteration changes, EEPROM read-cycle quirk and Btrfs parity fixes.

移植 Linux 4.9.261。在华为 PCI 表的 91a0 后补入 88SE9215 的 DMA 别名，保留原有相邻条目。同步设备映射队列遍历、EEPROM 额外读取周期和 Btrfs 奇偶校验改动。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.260-261.xz) SHA-256 `95e300a33e05865c67f599bb40a568703eb59c672dcbacaaffafc25aa4e8d96f`

## 4.9.262 · Kirin 970 ARM64

Port Linux 4.9.262. Keep the Huawei MMC decoder and CMD6 default while applying the partition timeout fallback. Adapt three CP210x IDs to the local table. Restore the paired stable USB/IP host bus-ID lock interface and implementation (stub.h, stub_main.c) needed by the existing probe/disconnect paths, together with the matching stub_dev lifecycle and socket changes. USB/IP stays disabled in Snow. Track a successful MAX6657 pause explicitly before restoring the LM90 config, resolving two GCC diagnostics. The X-Gene MSI driver is absent.

移植 Linux 4.9.262。保留华为 MMC 解码和 CMD6 默认值，补齐分区切换超时回退，按本地表加入三条 CP210x 设备号。USB/IP 的探测和断开路径已有逐项加锁调用，补入配套的 stub.h 和 stub_main.c 并同步 stub_dev 的关闭与套接字处理。手机配置继续关闭 USB/IP。LM90 仅在成功暂停 MAX6657 后恢复配置，消除两条编译警告。这棵树没有 X-Gene MSI 驱动。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.261-262.xz) SHA-256 `2152685c1a294e06e149c8e60bf29c13ee92d8845686f6dbb5004093472e51fe`

## 4.9.263 · Kirin 970 ARM64

Port Linux 4.9.263. Save timed futex and poll restart state through the common helper. Keep the separate restart_block header and implement the x86 hook in signal.c because Snow carries status in thread_struct. Preserve ARM64 native and compat dispatch. Keep the gadget string buffer stable, use the shared 126-byte limit and handle an empty string. Include ext4 system zones, whiteout rollback and RPC cleanup.

移植 Linux 4.9.263。定时 futex 和 poll 经通用助手记录重启信息。保留独立的 restart_block 头文件，x86 的状态在 thread_struct 中，配套钩子放在 signal.c。ARM64 原生和兼容分发保持不变。USB 字符串复用原缓冲区，统一 126 字节上限并处理空字符串。同步 ext4 系统区域、whiteout 回滚及 RPC 清理。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.262-263.xz) SHA-256 `d1ab3f7e8bfb43fa4135877a4e9f24bff4e6b5d10f90da0b37e3e04a3ad70659`

## 4.9.264 · Kirin 970 ARM64

Port Linux 4.9.264. Bound ARM64 exclusive-store retries at 128 with Snow's software PAN access windows. Keep PI proxy start under wait_lock, recheck late acquisition at cleanup, handle non-PI pending robust words and separate retry from address faults. Restore the upstream sign bit index 11 for both 12-bit WAKE_OP fields. Keep Snow's two layout annotations and explicit exiting reset. Preserve .253 ACPI rollback under the ID allocator, including failed names and final destruction. With NFSv3 and v4.1 enabled the optional flexfiles layout follows NFS_V4. Snow keeps NFS off.

移植 Linux 4.9.264。ARM64 独占写最多重试 128 次，保留软件 PAN 访问保护。PI 代理加锁在 wait_lock 内启动，清理时复查迟到的所有权交接。区别可重试状态和访问错误，处理非 PI 待完成的健壮锁。WAKE_OP 两个 12 位参数恢复上游符号位索引 11。保留两处布局注解与 exiting 清零。ACPI 切换 ID 分配器时保留 .253 的回滚，补齐命名失败和最后一次释放。可选测试配置的 flexfiles 默认值跟随 NFS_V4，Snow 正式配置仍关闭 NFS。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.263-264.xz) SHA-256 `c38c29da1be91ebd5bf418f0a96ad6602ef03f46452a2990e2a4e6cc281e4122`

## 4.9.265 · Kirin 970 ARM64

Port Linux 4.9.265. Preserve the Snow ACM notification counters outside BREAK. Follow asserted BREAK semantics and pair both TTY writers on read_lock. Include only the two dependent CDC ACM hunks from patch-4.9.286-287.xz for the push and serialization, tracked for later deduplication. Keep the interface rollback and DTR log change. Stop the ext4 journal before dropping the whiteout inode, unwind audit workers and move IPv6 connection checks to TCP/DCCP.

移植 Linux 4.9.265。保留 Snow 的其余 ACM 计数规则，按 BREAK 有效位上报。单独补入 patch-4.9.286-287.xz 中 CDC ACM 的两个配套片段，让两个写入端共用 read_lock，并在解锁后主动提交，后续按已合入处理。同步接口回滚和 DTR 日志调整。ext4 先停止事务再释放 whiteout，完善审计线程回滚，并将 IPv6 连接检查移至 TCP 和 DCCP。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.264-265.xz) SHA-256 `d19b975b1968bcd5b88c3b21291267fe9e96143db3484041c487a376f8968147`

### 4.9.265 · ext4 rename

Follow-up for 4.9.265. On a rejected encryption context, release the buffers without stopping a transaction that has not been started. Keep the permission check and its error unchanged. Take only the fs/ext4/namei.c hunk from 4.9.268 and account for it when importing that release.

4.9.265 复查修正。跨目录重命名在加密上下文检查失败时只释放缓冲区，保留原检查和错误码。此时尚未启动日志事务。仅引入 4.9.268 的 fs/ext4/namei.c 片段，后续移植时核对去重。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.267-268.xz) SHA-256 `47efcafbf639de37bce5f60ee4dc2b455dfe5046d554bd48d8d4c39f53f1c86b`

## 4.9.266 · Kirin 970 ARM64

Port Linux 4.9.266. Check the pSCSI request chain cleanup, the zero-bitrate path in FlexCAN and default channel selection in mac80211. Preserve the vendor tree surrounding the CIFS mapping and oplock updates. All fourteen paths applied directly.

移植 Linux 4.9.266。检查 pSCSI 请求清理、FlexCAN 零速率处理和 mac80211 默认信道选择。保留 CIFS 映射刷新和机会锁处理周边的华为实现。14 个路径全部直接应用。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.265-266.xz) SHA-256 `b0aa5099d74a76b983f450e9d7d8b61ee33d180bcb33a1defc52f548a2ba07f5`

## 4.9.267 · Kirin 970 ARM64

Port Linux 4.9.267. Keep the missing VUDC device guard ahead of locking. Pick the RX/TX field correction from .268 now. Recheck the gadget and socket state after sleeping, balance worker references and leave IRQ restoration to the outer lock. Check compat table initialization, direct I/O, OCFS2 and Xen lock prerequisites.

移植 Linux 4.9.267。补齐 VUDC 设备判空并提前带入 .268 的收发字段更正。创建线程后重新验证连接条件，失败时释放资源，统一由外锁恢复中断状态。核对兼容表初始化、直接 I/O、OCFS2 及 Xen 锁依赖。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.266-267.xz) SHA-256 `cf20862a21ecd7ff22bd1e5cf8607d15e26476d2b1f8e1bcb994c6ab45499353`

## 4.9.268 · Kirin 970 ARM64

Port Linux 4.9.268. Do not reapply the ext4 rename hunk carried by .265 or the VUDC TX correction in .267. Serialize USB/IP stores and event processing, cover stub down and unwind the mutex on worker failures. Keep SCTP's timer-compatible lock order through the .269 revert. Snow lacks the x86 i8042 force-mux table. Include only the two HSO mux cleanup hunks from patch-4.9.284-285.xz to avoid unregistering an unowned minor. Track them for later deduplication.

移植 Linux 4.9.268。核销 .265 的 ext4 重命名修复与 .267 的 VUDC 发送字段修正。串行化 USB/IP 写入与事件处理，补齐主机断开和创建线程失败的锁配对。保留与 SCTP 定时器一致、.269 将恢复的锁顺序。Snow 缺少 x86 i8042 强制复用表。只补入 patch-4.9.284-285.xz 的 HSO 复用端口清理两处改动，避免重复注销或注销未取得的次设备号，后续移植须去重。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.267-268.xz) SHA-256 `47efcafbf639de37bce5f60ee4dc2b455dfe5046d554bd48d8d4c39f53f1c86b`

## 4.9.269 · Kirin 970 ARM64

Port Linux 4.9.269. Reject WAIT with CLOCK_REALTIME at futex dispatch. Adapt masked PID lookup to Snow's TGID reader, serialize SCTP registration in process context and keep CMD11 retry on the power-cycle path. Restore both DWC3 queue admission and the connected transition after stopping transfers (71ca43f30df9). Retain local ACPI and USB descriptor cleanup. The PPC entry-flush path is absent. Adapt Realtek quirk ordering and AHCI error propagation.

移植 Linux 4.9.269。futex 分派拒绝 WAIT 与 CLOCK_REALTIME 的组合。将 PID 校验扩展至 Snow 的 TGID 读取，保护 SCTP 延迟注册，保留 CMD11 断电重试。参考 71ca43f30df9 补齐 DWC3 复位期间的请求检查和停止传输后的连接状态恢复。保留已有 ACPI、USB 描述符清理。跳过缺失的 PPC 入口刷新逻辑，适配 Realtek 表项排序与 AHCI 错误返回。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.268-269.xz) SHA-256 `a57ee7fea4a0a850bddb134b79094159c816b9adf16a6c9b6f2f81cc34cacd61`

### 4.9.269 · Hi11xx TTY

Fix the Hi1102A and Hi1103 resume counter declaration after 4.9.269 hides the legacy ASYNCB_SUSPENDED flag in kernel builds. Cover the tty_port_suspended() path on Linux 4.7 and newer as well as the guarded legacy path. Keep the loop limit, delay and user ABI unchanged.

4.9.269 在内核构建中隐藏了旧的 ASYNCB_SUSPENDED 标志。同步修正 Hi1102A 和 Hi1103 的串口恢复计数器声明，覆盖 Linux 4.7 起的 tty_port_suspended() 路径与旧路径，保留原等待次数、间隔和用户接口。

## 4.9.270 · Kirin 970 ARM64

Port Linux 4.9.270. Keep the already reverted LM80 probe and complete the fan-divider prerequisite. Pair GD-ROM allocations with rollback and removal. Propagate NIU read errors without leaving PIO active, include the .278 success-result correction. Complete the RXE response setup unwind and take only the .331 socket cleanup guard. Recheck the remaining .331 destroy hunk separately when reached.

移植 Linux 4.9.270。保留已有的 LM80 探测回退并补齐风扇分频设置的变量声明。修正 GD-ROM 分配失败和移除路径。NIU 退出前关闭 PIO，提前纳入 .278 的成功返回判断。补齐 RXE 接收队列初始化失败时的发送队列清理，仅提前纳入 .331 的空套接字检查，保留其销毁流程修改供后续单独核对。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.269-270.xz) SHA-256 `096f3c831f6c0994e4c686c35bf5b0b18b740fde9c79769dd6db7875600535cd`

## 4.9.271 · Kirin 970 ARM64

Port Linux 4.9.271. Keep Snow's managed SPI ownership. Set both HSO control writes to OUT while retaining the earlier registration cleanup. Map Telit LE910-S1 IDs to Snow's interface-2 no-control list. Restore the missing shared RX flag and its mac80211 consumers from the matching stable tree, required by the existing ath10k driver. Retain the vendor key-link context. Read the mlx4 response status once and initialize the module ID to a rejected value.

移植 Linux 4.9.271。沿用 Snow 的 SPI 托管释放逻辑。修正 HSO 两处输出请求的管道方向，保留已提前合入的注册清理。按旧式接口表适配 Telit LE910-S1，仅禁用接口 2 的控制操作。按对应稳定版补齐 ath10k 依赖的接收标志和 mac80211 处理路径，保留本地接入逻辑。mlx4 模块 ID 默认为无效值，响应状态只读一次。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.270-271.xz) SHA-256 `0251186d8d78579cb84637d114b93f8d19ac1a494ef9b0c27a5f6bee65ca40fe`

## 4.9.272 · Kirin 970 ARM64

Port Linux 4.9.272. Include the complete Bluetooth cleanup follow-up from Linux 4.9.280 (upstream e04480920d1e) so the enabled HCI path never calls lock_sock() under the socket list spinlock. Keep cleanup at final device release and let dead sockets rebind. Recheck all four paths when reaching 4.9.280.

移植 Linux 4.9.272。提前合入 4.9.280 的蓝牙注销修正，避免在列表读锁内进行可睡眠操作。保留最终引用释放与重新绑定处理，到 4.9.280 时需按四个文件去重。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.271-272.xz) SHA-256 `5ecd128cd3f4e8a823b9dad468cfe887436cd077bd25d1c61bff42f3f1d3649f`

## 4.9.273 · Kirin 970 ARM64

Port Linux 4.9.273. Backport the 4.9.276 SCSI error-thread reset (upstream 93aa71ad7379), pair host-directory accounting with successful TMF creation, and acquire the proc task reference after the opener check. Keep Snow's per-event bonding lifetime, the existing NCM/RNDIS SSP descriptors and the Huawei workqueue hooks.

移植 Linux 4.9.273。提前合入 4.9.276 的 SCSI 线程错误指针修正，按 TMF 队列的创建结果配对主机目录计数，在写入者通过校验后才获取任务引用。保留独立的绑定通知、已有的 NCM/RNDIS 描述符和华为工作队列钩子。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.272-273.xz) SHA-256 `7b6103fd12827c404d7943514698895811f60122d83359a7f4cee637a92ff162`

## 4.9.274 · Kirin 970 ARM64

Port Linux 4.9.274. Restore the missing mac80211 supported-band prerequisite (upstream 21a8e9dd52b6, Linux 4.9.90) before applying 0ee4d55534f8. Handle station resources, beacon copying and the two Minstrel callers on early return. Clear released SCSI transport pointers. Preserve Huawei OTG teardown and keep the unrelated constant warning policy GCC-only.

移植 Linux 4.9.274。补齐 4.9.90 的 mac80211 频段查询及调用方，缺少信道上下文时正确退出，回收未移交的资源。清空已释放的 SCSI 传输指针，保留华为 OTG 退出顺序和现有 GCC 常量警告策略。

Prerequisite: https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.89-90.xz
SHA256: bab9bb8e689d7a6af4b7b688bed7f5ccaaa472916ccaa475b4e2fb9d2e2137e1

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.273-274.xz) SHA-256 `b9b2d7ae0cb8fdecacda52f50581d905fd7ddddd9cf50aa3165669f6d0eed2d2`

## 4.9.275 · Kirin 970 ARM64

Port Linux 4.9.275. Use page_to_pgoff(tail) for file-backed futex keys, with PAGE_SIZE offsets for THP and hugetlb. Preserve Snow's freeze_page / unfreeze_page and three-argument try_to_unmap. Pass an unquoted token to Snow's stringizing __section macro for the VM diagnostic. Cancel the delayed kthread timer before rechecking ownership.

移植 Linux 4.9.275。文件映射的 futex 键按基础页计算尾页偏移，保留 Snow 的大页冻结、解冻和三参数反向映射接口。按现有宏的字符串化规则指定调试段，延迟工作先取消定时器再检查并发取消。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.274-275.xz) SHA-256 `eef1c3074e25a5590cc74508c27e6193e045f01c2a283bbfd54bc955b9c07a53`

## 4.9.276 · Kirin 970 ARM64

Port Linux 4.9.276. Keep the single SCSI error-thread reset from .273. Finish EMS USB buffer teardown before releasing the netdev. Keep Snow's digested-name layout and copy both hash fields. Pin the writeback css and remove the inode dump hook, retaining block tracing. The DA9052 regulator implementation is absent and disabled. This intermediate upstream HCI shutdown order is reverted in .279. Build checks only, do not deploy.

保留 .273 已引入的 SCSI 错误处理线程复位。先回收 EMS USB 缓冲，再释放网络设备。沿用本树文件名摘要结构并写入两个哈希字段。补齐回写引用管理并移除脏 inode 日志钩子。DA9052 稳压器实现缺失且未启用。此版蓝牙关闭顺序由 .279 撤回，仅用于构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.275-276.xz) SHA-256 `0bf2244287d2b1415ca5384ef889226e25afe18aaef3408797da7a2ad75c9000`

## 4.9.277 · Kirin 970 ARM64

Port Linux 4.9.277. Keep both Snow MPTCP socket paths while applying the IPv4 and IPv6 PMTU changes with the TCP MSS export. Map the u-blox R6xx reservation to the existing interface-3 blacklist pointer. Recheck iSCSI attribute namespaces, CP210x, USB link-state intervals and reproducible build timestamps. The temporary .276 HCI order remains until .279. Build tests only.

沿用 Snow 的 MPTCP 套接字处理，补齐双栈 PMTU 访问与 MSS 导出。u-blox R6xx 沿用本树的接口 3 保留表。复核 iSCSI 属性分类、CP210x、USB 链路省电判断及构建时间戳。蓝牙关闭顺序仍待 .279 撤回，仅用于构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.276-277.xz) SHA-256 `8350f5dd73eb3e7e64eaef31071981cfd5f5794760babb837d801b9661c92747`

## 4.9.278 · Kirin 970 ARM64

Port Linux 4.9.278. Keep the single NIU completion check from .270 and the TIPC header move from .253. Wire built-in UNIX_SCM without dropping MPTCP. Carry the RX buffer cleanup with local lifetime adjustments for three USB-CAN drivers: hold each resubmitted URB until synchronous kill, clear freed slots, unwind failed starts and drain channels before releasing their private data. CAN is disabled on Snow. Define the unused NAT address length on the port-only path, eliminating a new GCC diagnostic. HCI order is still pending .279. Build tests only.

保留 .270 NIU 结束标记及 .253 TIPC 取头顺序，接入 UNIX_SCM 并保留 MPTCP。三个 USB-CAN 驱动同步停止重新提交的接收请求，清空已释放的槽位，处理启动失败及多通道释放次序。明确仅指定端口时的空地址长度，清除新增的 GCC 诊断。默认配置未启用 CAN，蓝牙关闭顺序仍待 .279 撤回。仅用于构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.277-278.xz) SHA-256 `cf1ca257cc9a33b111fc3fb38d31d7ad4bd6f8201a442b5ce488494da4f20001`

## 4.9.279 · Kirin 970 ARM64

Port Linux 4.9.279. Revert the .276 HCI shutdown move while keeping the .272 lifetime fix. Check CAN filter lock ordering, RTL8152 PM balance, SKB head length, Btrfs multi-bio write status, SPI receive timing and RT5033 selector bounds. Build tests only.

完整撤回 .276 的蓝牙关闭顺序变更，保留 .272 的引用管理修复。复核 CAN 过滤器的锁顺序、RTL8152 电源管理、SKB 头长、Btrfs 多请求回写结果、SPI 接收时机和 RT5033 档位数。仅用于构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.278-279.xz) SHA-256 `1ca9878f9b58405d4caed968248ddeccff2b48739299d3b62d4a902c680d2eb1`

## 4.9.280 · Kirin 970 ARM64

Port Linux 4.9.280. Keep the HCI lifetime changes advanced in .272 and the FEC removal order already in Snow. Treat SCSI optical event 3 as media change. Bind Telit FD980 via Snow's existing control/serial blacklist and retain the local pipe quota checks. Validate USB OTG delayed work, V4L2 unwind and ALSA disconnect ordering. Build tests only.

核对 .272 前置的蓝牙生命周期处理与本树已有的 FEC 释放顺序。光驱事件 3 按介质变化处理。Telit FD980 使用本树的指针式接口规则，管道保留本地配额检查。复核 OTG 延迟任务、V4L2 入队失败回退和 ALSA 断开顺序。仅用于构建检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.279-280.xz) SHA-256 `e550a6e75bfdf0f6f52d856da2c6b507c6ceadfbad7137448224d08cd414dae0`

## 4.9.281 · Kirin 970 ARM64

Port Linux 4.9.281. Adapt both DesignWare MMC changes to the split HI3xxx tasklet. Use the prepared stop command, issue it once before data-error DMA teardown, skip the DRTO/EBE abort and avoid waiting for an unsent stop. Serialize DMA cleanup ownership with the completion IRQ and allow the external engine to omit reset. Keep Snow CFI and add sanitizer text. Check MSI locking, HIDP wait queues, I2C short reads and PPP naming. Build and host checks only.

沿用 HI3xxx 的停止命令构造与状态机。数据错误时先发必要的停止命令，超时或结束位错误时跳过。中断和任务下半部只清理一次 DMA 映射，外部引擎允许没有复位回调。保留 CFI 段，复查 MSI 锁、HIDP 等待队列、I²C 短读和 PPP 命名。尚未在设备上验证。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.280-281.xz) SHA-256 `592f04ddbb23729317685221e1f3e3820dec61676b46430f1c7a1b597b4bbfd2`

## 4.9.282 · Kirin 970 ARM64

Port Linux 4.9.282. Keep Snow's interface-6 blacklist while adding just the
two FG150 matches. Drop .280's CH341 bulk length as reverted upstream.
Keep .278 ESD receive ownership and correct the two error counters.
Use started requests for equal DWC3 indices. Build tests only.

移植 Linux 4.9.282。保留本树的接口 6 黑名单，补入 FG150 的两种接口。
按上游撤销 CH341 长度覆盖，修正 ESD 计数顺序与 DWC3 环满判定。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.281-282.xz) SHA-256 `c6ab969e665c719488defff26b016395dada348a3d9324260f0a4f943726f6ec`

## 4.9.283 · Kirin 970 ARM64

Port Linux 4.9.283. Keep the inquiry limit and one pre-lock vendor
shutdown in hci_dev_do_close. A direct application would call it twice.
Ignore duplicate synchronous connection completions before registration.
Preserve Huawei's task LRU initialization and USB diagnostic while fixing
the null endpoint path. Correct PowerPC weak binding despite a spurious
merge match. Retain Snow's separate 8/16-bit TC358743 accesses: 4b0755e
addresses the 8-bit helper, not the 16-bit one. Explicitly guard an
empty IPv4 exception chain before removing the oldest entry. Build tests only.

移植 Linux 4.9.283。保留查询长度限制，只在请求锁之前调用一次蓝牙厂商
关闭回调。同步连接事件去重，保留本树的 LRU 初始化和 USB 日志。修正
PowerPC 弱符号，核对主线补丁后保留 TC358743 的 8/16 位访问。增加 IPv4 路由
例外链表为空时的保护，消除编译器的未初始化指针警告。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.282-283.xz) SHA-256 `1ee776cc22c9801019d8301d376005fe6c863e35ae94383157444fcf7c61db6a`

## 4.9.284 · Kirin 970 ARM64

Port Linux 4.9.284. Stop the dispatch queue timer before Huawei's
rescue/idle timers and dispatch work. Keep the earlier ION failure
return, as this allocator has no live sync on that path. Update both
SCTP address families and all callers. Include the ASCONF return
value correction (557fb5862c92) and whole-address length check
(f8373d7090b7) from mainline. Build tests only.

移植 Linux 4.9.284。先同步停用队列定时器，保留华为救援和空闲定时器
及工作项的回收。保留 ION 已有的空页返回。同步 SCTP 两种协议族及所有
调用者，按主线补正 ASCONF 返回值判断和地址参数长度校验。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.283-284.xz) SHA-256 `47162df257074a28061eef37261f2c91418003cbe01a7320e6b9097bcf660458`

## 4.9.285 · Kirin 970 ARM64

Port Linux 4.9.285. Skip the two HSO mux rollback hunks already in
Snow since 4.9.268. Classify iSCSI iface_enabled under NET for both
show and visibility. Map LN920 and Foxconn T99W265 interface flags
to the local option driver, keeping one ZTE 0094 match. Pair the
governor attribute put with schedutil release and balance the failed
kobject add path. Keep Huawei's non-default dynamic array ownership.
The separate blu_schedutil copy is unchanged. Build tests only.

移植 Linux 4.9.285。跳过 .268 已有的两处 HSO 回滚修改，修正 iSCSI
接口启用属性的网络参数分类。适配 LN920 和 Foxconn 的接口掩码，去掉
重复的 ZTE 匹配。补齐标准 schedutil 释放及注册失败回收，保留华为
动态参数的所有权规则。独立的 blu_schedutil 实现未改。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.284-285.xz) SHA-256 `705a0d824151c023fcadadf93ca18d6bf2a385fb41718e1e96bf4cf0781fddc4`

## 4.9.286 · Kirin 970 ARM64

Port Linux 4.9.286. Keep the specific 860/870 entries before the
vendor tree's Samsung 8-series fallback so the ATI-only NCQ quirk
is reachable without changing other models' TRIM flags. Keep sk_uid
alongside sk_peer_lock. Guard the host testusb speed ioctl for builds
against the 4.9 USB headers. Build and offline checks only.

移植 Linux 4.9.286。Samsung 860 和 870 优先于 8 系列通配项，
使 ATI 控制器的 NCQ 限制生效，保留其他型号原来的 TRIM 标记。
套接字保留 sk_uid 并增加对端凭据锁。为 testusb 兼容没有测速
命令的 4.9 用户态头文件。仅完成构建及离线检查。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.285-286.xz) SHA-256 `593a1336e8202bf2b2f283dee6154b6eeb040b0d07142bd74e821759813fc167`

## 4.9.287 · Kirin 970 ARM64

Port Linux 4.9.287. Keep CDC ACM byte-identical: reverse application
confirms both the BREAK push and read-side locking were already taken
at 4.9.265. Set UNREGISTERED before mdio registration so the caller
can free an unsuccessful bus. Check paired PTE/PMD COW handling and
the USB LED dependency. Build and offline checks only.

移植 Linux 4.9.287。反向检查确认 .265 已有 CDC ACM 的 BREAK
推送及读取锁，两处均不重复应用。MDIO 在注册前切换状态，失败后
由调用方释放。同步检查普通页与大页的写时复制处理和 USB 指示灯
依赖。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.286-287.xz) SHA-256 `b2732a6d8310cb0e82b09cc74f684857c3d12aa27d1a684e65ca3be344ae886c`

## 4.9.288 · Kirin 970 ARM64

Port Linux 4.9.288. Map Telit 1bc7:1204 to the existing ff-class
no-setup-0/reserve-1 mask and route Sierra 1199:90d2 via SWI.
Include both Nacon entries. Omit the temporary MDIO put_device
reversed in .289 to leave one release at mdiobus_free.
Build and offline checks only.

移植 Linux 4.9.288。Telit 仅匹配 ff 类，接口 0 跳过控制设置、
接口 1 保留，Sierra 设备走 SWI 路径。补齐 Nacon 两处表项。
跳过 .289 撤销的 MDIO 额外引用释放，保留单次释放。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.287-288.xz) SHA-256 `4c19b926bf70720a8c277750ca488b81418aaec737f3c20b9fb52690985fd4f7`

## 4.9.289 · Kirin 970 ARM64

Port Linux 4.9.289. Handle higher SDHCI OCR bits only when advertised
and preserve Huawei's fixed 1.8 V VMMC override. MDIO already has the
reverted state because the transient .288 put was omitted. Check
regmap allocation order, USB maxpacket and batman-adv cleanup.
Build and offline checks only.

移植 Linux 4.9.289。为声明支持的 SDHCI 平台补齐高端电压区间，
保留华为强制 1.8 V 分支。MDIO 已处于撤回 .288 额外释放后的
状态。核对寄存器缓存、USB 包长及网状网络失败清理。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.288-289.xz) SHA-256 `40b92a0fbac67e142e4cb76c5c386863cd80f228760db58087f136f38274e8fb`

## 4.9.290 · Kirin 970 ARM64

Port Linux 4.9.290. Unwind HSO allocation failures in reverse and
handle a full network table before registration. Size VMK80xx TX
using the TX endpoint, carrying the one-line correction in 4.9.320.
Check zsmalloc PFN sizing, SCSI module ordering and USB descriptors.
Build and offline checks only.

移植 Linux 4.9.290。HSO 按资源获取进度回收，网络表满时拒绝
注册。提前采用 4.9.320 中 VMK80xx 发送端点的一行修正。
核对 zsmalloc 页帧位宽、SCSI 模块引用及 USB 描述符。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.289-290.xz) SHA-256 `6a749040cb49a813ba80c56a7c2e9a61e58fb1384e156609a33015580aca48d8`

## 4.9.291 · Kirin 970 ARM64

Port Linux 4.9.291. Keep READ LOG timeouts and all seven libata
index slots together. Pair the last isolated page decrement with
zsmalloc teardown. Pin Binder LSM credentials until final proc free.
Preserve Snow's early MMC stop, bonding kobject ownership and MDIO
bus references. Apply memcg-first page-fault handling. Aardvark and
S5M8767 are absent here. Build validation only, no device test.

移植 Linux 4.9.291。同步更新 ATA 日志读取超时及七组索引，配对
zsmalloc 迁移和销毁屏障。Binder 凭据保留至进程对象最终释放。
沿用华为 MMC 出错即停传和 bonding 对象生命周期，配平 MDIO
引用。缺页时优先处理内存组，跳过树中不存在的 Aardvark 和
S5M8767 驱动。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.290-291.xz) SHA-256 `e41e30595d57d6d7fd51facdb3baa3a199fa9a2affe1b8b51ec3829c3e5c9cb3`

## 4.9.292 · Kirin 970 ARM64

Port Linux 4.9.292. Restore the missing vhost-vsock RCU hash readers
and teardown from stable before using its zero-length TX completion.
Copy Xen responses and re-read shared info after pull-tail. Keep Binder
LSM credentials pinned, restore the task EUID for sender attribution.
Map Telit LE910S1 to OUT ZLP with interface 0 control disabled. Preserve
MPTCP file release, thermal passive reset and randomized SysV layout.
Build validation only, no device test.

移植 Linux 4.9.292。补齐 vhost-vsock 哈希表的读取、注册和释放，
配套应用发送完成长度修正。Xen 复制响应后再访问。Binder 继续
使用固定的安全凭据，发送者身份恢复为任务 EUID。按旧版接口
映射 Telit 和 Fibocom 标志，保留 MPTCP、温控和共享内存布局。
尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.291-292.xz) SHA-256 `6482d4bf1d9e736ffefedd97aa593d81b21f9b2a77e920a6a52d918e57ad449c`

## 4.9.293 · Kirin 970 ARM64

Port Linux 4.9.293. Match the ASMT109x configuration disk literally.
Use the common pollfree helper with Binder's local inner lock and wait
for RCU before dropping the temporary reference. Keep the NFC SE and
device iterator callbacks distinct. Include the OSS signed bounds and
USB EP0 buffer limits. Direction handling follows in .294.
Build and source checks only. Not a device release.

移植 Linux 4.9.293。精确匹配 ASMedia 配置盘，Binder 在原有内部锁
下通知等待队列，解锁并经过 RCU 宽限期后再释放临时引用。
分别核对 NFC 安全元件回调、OSS 正值检查和 USB EP0 长度限制。
方向判断将在 .294 继续修正。尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.292-293.xz) SHA-256 `5a95ec18da8a2815b9a477a5b5f23a4506c76744a34f2780698938b7ee47fb80`

## 4.9.294 · Kirin 970 ARM64

Port Linux 4.9.294. Translate the four class-ff Telit FN990 IDs using
Snow's interface blacklists. Restore the missing LAN78xx OTP guard so
a bad signature cannot be masked by the second read. Correct EP0
direction checks and pair the second NFC iterator cleanup. Use Xen
late EOI for both split and shared handlers.
Build and source checks only. No device deployment.

移植 Linux 4.9.294。将四个 Telit FN990 ID 映射到原有接口表。
补齐 LAN78xx 的 OTP 签名错误处理，避免二次读取覆盖错误。
同步修正 USB EP0 方向、NFC 迭代器释放和 Xen 中断确认。
仅完成构建和代码检查，尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.293-294.xz) SHA-256 `aba5143390f8b331b4a68d4e4316094b8349cf86bef992227bdea1ce45ac70de`

## 4.9.295 · Kirin 970 ARM64

Port Linux 4.9.295. Complete the Holtek probe after the .293 USB
transport guard. Keep the .294 LAN78xx OTP guard while adding the
AT29M2AF device. Propagate QLCNIC VLAN allocation errors, select
the reported Kvaser clock and check the jack ID allocation.
Build validation only. Not tested on a phone.

移植 Linux 4.9.295。补齐 Holtek 鼠标的解析和启动步骤，新增
AT29M2AF 设备号，保留 .294 的 LAN78xx OTP 保护。配套更新
QLCNIC 错误返回、Kvaser 时钟和声卡插孔分配检查。
仅作构建验证，尚未上机。

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.294-295.xz) SHA-256 `a5b53d4f64054811e491e5f7b85f0ea62e3844ce36eaaa124ed4059efccf17aa`

## 4.9.296 · Kirin 970 ARM64

Port Linux 4.9.296. Drop FunctionFS endpoint and eventfd pointers
in the common release path. Limit the FL1100 quirk to TX length,
initialize IPv4 MIBs before TCP without moving Huawei MPTCP, and
keep the vendor SELinux hooks with the initialized protocol byte.
Build validation only. Not tested on a phone.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.295-296.xz) SHA-256 `265e331c24c4b1c6bc4d6ac746254019c1016453fbe78bfbac216081404d93ee`

## 4.9.297 · Kirin 970 ARM64

Port Linux 4.9.297. Move EL1 trap programming into the non-VHE
stub and initialize EL1/EL2 with the explicit reset masks. Retain
Snow's stronger 64-bit SCTLR checks and existing cpu_setup, including
IESB and DSSBS handling. Split out linux/build_bug.h. Gate QCA ROM
patching on the device query, and preserve connection address pointers
before iSCSI teardown.
Build validation only. Not tested on a phone.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.296-297.xz) SHA-256 `c8d243091eacaca14381e4964ff6ef8ffbe98a209f36605a481b68130c8fc21f`

## 4.9.298 · Kirin 970 ARM64

Port Linux 4.9.298. Wire FunctionFS stream_open and publish the UFS
HBA before callbacks, retaining the Kirin timer IRQ, remap and PM
sequence. Include Bluetooth registration teardown and initial LE
bounds checks. Preserve vendor trim flags and use the full-width
mballoc limit. Carry the writable PTE argument through KVM and the
post-FCS gianfar RX accounting order. Add the 9125 alias only.

Build validation only. Not tested on a phone.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.297-298.xz) SHA-256 `a0cc13f86919a06d75b4e85381095073c150ec2feb9a6fdb1794e7440ebc9f0d`

## 4.9.299 · Kirin 970 ARM64

Port Linux 4.9.299. Retain Snow's __ion_alloc grab and unwind. Use a
single shared user kref, bounded user count and private copyout pin for
both ALLOC and IMPORT. Reject unmatched frees and roll back on faults.
Keep the vendor IOMMU, compat and fdleak paths. For x86 shadow paging
carry per-level permissions through the older fetch signature.

Set up NFSv4 RPC before publication. Include just the two init_flags
ordering hunks for fs/nfs/client.c from the 4.9.301-302 incremental
(archive SHA256 3a07d83ad24d50df855ccfdbc0ecac24c8133543140219795e716b6c468a5da2).
Reserve a callback ID only for the selected client. Destroy the new
wait queue on allocation failure. NFS is off on this board.

Build validation only. Not tested on a phone.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.298-299.xz) SHA-256 `34d914cc879711b9eba7ac899b553266aeb05f3c83c2158b68b1f86fc98189e6`

## 4.9.300 · Kirin 970 ARM64

Port Linux 4.9.300. Pair the two USB HCD use-count updates with
kill and poison rejection barriers. Keep the LE header check ahead
of any field read and budget for the count and trailing RSSI before
delivery. Apply the negative CS guard to Snow's cached selector.

Restore the complete Brainboxes group, including class qualification
on the two IDs absent from Snow. Update the NAT provider and all
five callers together. Keep Kirin power and camera drivers intact.

Build validation only. Not tested on a phone.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.299-300.xz) SHA-256 `2a6db074b2dccd0bed11379973ea31bfaee3fe112c9b3434dae7721fd259d6b8`

## 4.9.301 · Kirin 970 ARM64

Port Linux 4.9.301. Check release-agent permissions on cgroup
creation, remount and writes. Keep the full TIPC link length until
the monitor boundary and check the domain count against the array.
Free the Moxart host after the last register access.

Build validation only. No device boot or hardware test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.300-301.xz) SHA-256 `ce8bbf678c086b06bf8039a54577937b5b3f7eab03d5dcfd25b08fe994c5e2d5`

## 4.9.302 · Kirin 970 ARM64

Port Linux 4.9.302. The NFS client flag move and the Xilinx AXI
Ethernet PHY wait revert are already present from .299 and the
separate .300 follow-up. Leave those files unchanged.

Take the ASUS no-self-test quirk without adding a force-mux table.
Bring in the missing VT nospec header and use the legacy option
interface-5 reservation for the ZTE MF286D.

Reinsert the NFSv4 server on hostname allocation failure, since the
next migration candidate expects both list links. Keep the .302
composite OS descriptor checks and add just the RNDIS SET offset
guard from 4.9.308 before header arithmetic. Account for that line
when importing .308. Leave the new BPF default switch off.

Build validation only. No device boot or hardware test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.301-302.xz) SHA-256 `3a07d83ad24d50df855ccfdbc0ecac24c8133543140219795e716b6c468a5da2`

## 4.9.303 · Kirin 970 ARM64

Port Linux 4.9.303. Match Dell Wireless 5829e QMI on interface zero
for both SIM variants. Preserve the vendor product table and leave
serial reservations for the matching .304 option update.

Include only the two AX88179 RX hunks from 4.9.322 on top of .303.
Match the four-byte metadata width and bounded iteration, handling
padding and optional dummy entries together. Skip this file at .322.

Take the upstream zram selftest counterparts with shared SKIP handling.
Check their syntax without running destructive storage tests. The
added unaligned-access warning option is confined to Clang.

Build validation only. No device boot or hardware test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.302-303.xz) SHA-256 `85dfe7f3965b123b00a66d7ddf620c6ea88a3e32d408487862c2d3c605d71746`

## 4.9.304 · Kirin 970 ARM64

Port Linux 4.9.304. Preserve the Huawei DWC3 suspend test inside
the bottom-half exclusion. Keep the .302 TRB write barrier. Apply both
Xilinx USB endpoint checks independently of the AXI Ethernet revert.

Replace the Huawei global RNDIS lock in both rndis and f_rndis with
one IRQ-safe queue per instance. Publish only complete responses,
keep a claimed reply until the copy ends, drain pending replies on
reset, and notify outside the lock. Limit short GETs to wLength
and report only the header on unsupported queries. Rebuild consumers
of rndis_params against the new symbol versions.

Translate Dell 5829e reservations (0 and 6) and Telit LE910R1 control
and flash flags to the vendor option tables. Drop the CH341 5512
entry. Start DISC on GSM opening timeout without importing ADM mode.

Build validation only. No device boot or hardware test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.303-304.xz) SHA-256 `6d9cefc20044c81560f563dc32d492996d57d586e6e44a01cf7c087992efd9ea`

## 4.9.305 · Kirin 970 ARM64

Port Linux 4.9.305. Apply the EFI variable-store checks to the
vendor entry points. Keep the FN990 MBIM special case ahead of
the generic match without claiming vendor-class serial interfaces.
Preserve GadgetFS busy ownership and clear failed descriptors.

Complete the reference handoff from Florian Westphal's upstream
c3873070247d9e3c7a6b0cf9bf9b45e8018427b1. The stable delta adds a
conditional reference but leaves the unconditional sock_hold in
place. Drop the second acquisition so each owned socket has one
release. Adapt both callers to the bool result and rebuild modules
that import nf_queue_entry_get_refs.

Build validation only. No device boot or hardware test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.304-305.xz) SHA-256 `7dc1be90f7f0d350ec24fb173b39e41902ab5ffa2dc7dbe7a26d98dbdeb5b398`

## 4.9.306 · Kirin 970 ARM64

Carry the ARM64 PSCI/SMCCC, BPF and Xen changes. Preserve Huawei's AArch64 wrappers and pair the ARM32 declarations with their assembly definitions. Supply the missing ARM processor-table, exception and resume prerequisites and pair Xen grant revocation with page references. Keep the init attribute in its local header. This is an ARM port. The x86-only retpoline series and related module plumbing lack their base in this tree and are excluded. No boot claim.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.305-306.xz) SHA-256 `5d8d6d6bb2395343bc12aaf0098839eddb44631a8efdb4aa3427b8c2d8ca9214`

## 4.9.307 · Kirin 970 ARM64

Keep the local reciprocal-parent guard and missing-parent diagnostic when matching batman-adv iflinks across namespaces. Preserve the earlier Xilinx PHY reference fix. Propagate both read and preload failures in the new TS4900 GPIO output sequence before asserting output enable. Include the ARM vector-label and optional CPU-report corrections.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.306-307.xz) SHA-256 `fc74cffb397ab0b99873805586e1e94c4863a8d23dfe88cbfaec2cf96b81cdf3`

## 4.9.308 · Kirin 970 ARM64

Skip only the RNDIS SET offset guard. It already landed with the .302 port, as confirmed by unique reverse and forward replay on the immediate parent. Retain per-instance response locking and HALT cleanup. Drop all three controller dev.driver stores in the UDC core without changing the gadget association, rollback handling or HiSilicon disconnect flag. Process the other 16 sections normally.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.307-308.xz) SHA-256 `61341bc73eb081fb2225bff2d8ca0dfbde6625566a65e355d119e5b27ebcb7a0`

## 4.9.309 · Kirin 970 ARM64

Keep the device reference local until binding succeeds. Pair explicit LLC bind with its missing socket lock, guard dev_put on this tree and balance autobind's temporary SAP reference after add_socket takes its own. Validate the ST21NFCA fields before allocating the fixed destination and variable parameters, and consume both handled event buffers and netlink-owned transactions on errors. Keep the Huawei PCM timestamp reset under the stream lock. Retain the stable ACPI, network and audio changes.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.308-309.xz) SHA-256 `a7aae23e462d81fbaec803a47b27fe5c2939dc282a3d4ede653717b128d4882c`

## 4.9.310 · Kirin 970 ARM64

Carry stable ARM64 capability, timer and BHB changes on the HiSilicon entry ABI. Keep IDs 0..22, HHEE, ENYO, effective CTR, SSBS, TPIDR_EL1, vector alignment, FIQ and the optional PMU path. Populate jump labels only after detection. Keep the two-read counter check and allow partial timer callbacks. Require the branch hardening implementation for BHB. Reconcile the shared PSCI handler with stable to remove an older partial merge. Keep WA2 state changes separate from WA1/WA3, restore the host VBAR on VHE and retain the host callback flag while pinned. Avoid HHEE's PSCI macro collision. Firmware behavior needs hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.309-310.xz) SHA-256 `5fe35faeea9b393031b08fe9457a04d63815206d6b1f002361730928da635f0f`

## 4.9.311 · Kirin 970 ARM64

Retain the vendor init PLT and ENE dispatch grouping. Use three-cell
SPEAr DMA descriptors, consume kgdboc setup arguments and expand the
optional PTP dependency for this Kconfig. Append the x86 MSR save group
to the DMI list and use the pointer already held by DRBD queues.

Keep the original SoCFPGA and ASoC callbacks across the two exact
change/revert pairs with .313. The OMAP DWC3 file is absent.
The ARM64 build is experimental and has no hardware qualification.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.310-311.xz) SHA-256 `dbbb473267776a9c994ef56cc9acadd26a3da9c84ed81111f0c5dbf5bf8e6a99`

## 4.9.312 · Kirin 970 ARM64

Apply the full incremental set. Use the OVS action-size sum check
with the tree's existing EMSGSIZE return. Preserve the paired packet
send error paths, ext4 accounting and USB MIDI drain ordering.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.311-312.xz) SHA-256 `69fdf5f3474020646bf74f40f760f4dccae4a4c822a959691b8d5d8f22934656`

## 4.9.313 · Kirin 970 ARM64

Reset both deactivation states at ConfigFS unbind under the existing
spinlock. Keep the HiSilicon EP0 handling and request cleanup. Map the
five serial IDs to the existing pointer-based option tables.

Use the local non-ADM retry initialization. Bound both T1 countdowns
for the newly valid N2 of zero and keep positive T1 semantics. Skip
the empty CLD payload copy. Restore microcode before saved MSRs while
retaining the DMI hook. The .311 SoCFPGA and ASoC inverse pairs have
no remaining delta.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.312-313.xz) SHA-256 `b29d096d4233cb21af4a7d199d4f903dda0f4253b06a2fb41dee9baced0f0a26`

## 4.9.314 · Kirin 970 ARM64

Keep a single owned reference to the AMBA device tree node in GRCAN.
The path lookup already returns one. Use the new full RX budget and
drain TX echoes independently after the timer and DMA fixes in .313.

Bound HCI numbers to fit the existing name array. Preserve registration
cleanup and both userfaultfd copy paths. Carry DRBD status casts and
the Realtek SD power transition sequence.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.313-314.xz) SHA-256 `ea0f91f0518e03af09912dc2ffdf426679535603727e58ef44116c8608f5cd8d`

## 4.9.315 · Kirin 970 ARM64

Add only the four Fibocom matches to the legacy option table. Preserve
class filtering, existing blacklist pointers and match order. Clear the
CDC-WDM response state under the existing lock on last connected close.

Keep the adjacent-feature iteration fix and terminate at start zero
instead of exposing the full mask after visiting bit 0. For ASoC range
controls take the inclusive maximum from 4.9.324 into account. Check
the complete request before changing either channel, use native long
inputs and match the lower platform cap to the advertised offset.
Review both later ASoC hunks as already addressed.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.314-315.xz) SHA-256 `1f55d105a1b99f77506c6d9ead5b642f1bfc8980016c42b1f6ec13c8be1fdad2`

## 4.9.316 · Kirin 970 ARM64

Honor the supplied CMD6 deadline for status polling, including the 30 s
cache flush and the iNAND erase steps. The vendor helper selected 5 s
or 10 min regardless of the request. If both the argument and the card's
generic time are zero, share the existing 500 ms MMC initialization
default. Keep SD programming time, Huawei DSM and command submission.

Keep the existing managed STMMAC PCI enable and omit the second disable
only on removal. Keep suspend and resume balanced. Carry the ARM32 BHB
branch form, input capability check and perf group revalidation.
Experimental ARM64 build only. No device or storage tests.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.315-316.xz) SHA-256 `9294ac14f27de98690acc2af77a8b88821548d2c8ce6c949fd46fbb9582bc974`

## 4.9.317 · Kirin 970 ARM64

Set DM_TARGET_IMMUTABLE on the local verity 1.4.0 implementation.
Use the matching 4.9 single-argument completion and read bi_error.
This also lets the optional OEM FEC path compile against blk_types.h.
The phone configuration keeps dm-verity disabled.

This tree accounts argv pointers in get_arg_page, before synthesizing
an empty argument. Count at least one slot and check room before size
multiplication. Keep the stable copy failure exit and non-empty paths.
Experimental ARM64 build only. No device, boot or storage tests.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.316-317.xz) SHA-256 `a9d9cd92015fa828485632eaf9b6690eb58fed61464546ec628e66fe24c1c26f`

## 4.9.318 · Kirin 970 ARM64

Keep Snow's F2FS flush and thread bookkeeping with the corrected
writeback accounting. Bring the signed ext4 dx_make_map result from
4.9.320 forward with the new error path. Check length-delimited dot
entries and space for the second record before following the offset.

Apply the NOR ready check to Snow's extra final erase verification.
Route the Qualcomm reference-clock calls to this tree's existing PHY
and read back the register there. The Kirin UFS host is unchanged.
Keep the stricter NFC TLV validation from .309. The Qualcomm PCI host
and PFUZE100 regulator in this increment are absent from this tree.

For RXE, signal the WQE with the opcode error before allocation without
freeing an uninitialized skb or a previous iteration's transmitted skb.
Keep packet cleanup on the existing post-allocation error paths.

SCO now locks before validating socket state. Check USB/IP error
ownership and the configuration lock. Build-tested for Kirin ARM64.
No device, power-loss or Bluetooth runtime validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.317-318.xz) SHA-256 `5b5c2370cd7b29976e574375f107609de1460e8b2666bea9abecb924d3044fc5`

## 4.9.319 · Kirin 970 ARM64

This increment is Intel specific. Port only the generic CPU status
entry and declaration on ARM when GENERIC_CPU_VULNERABILITIES is
selected. The Kirin 970 ARM64 configuration leaves it disabled.
Mark the reference document with this scope.

Leave eight x86 paths and the Intel boot-option document untouched.
This vendor baseline lacks the corresponding MDS, VMX and SRBDS
prerequisites and has unresolved markers in the x86 features header.
No claim of Intel mitigation, x86 support or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.318-319.xz) SHA-256 `90f4b34c98571d014d357cd14ebab1101a69f47ad74b160598c95325f0355a9d`

## 4.9.320 · Kirin 970 ARM64

Keep the vendor ACM menu, FDT command line and SLUB canary mask
while updating the stable random subsystem and its callers. Match the
u64 waiting helper's pointer type and undefine the generator itself.
The ARM64 configuration retains the new stable bootloader trust
default. Bootloader seed delivery has not been tested.

Handle a partial or empty architecture fill in the HiSilicon TEE
caller. Use the existing kernel API for the remaining bytes.
Select native waiting and little-endian array helpers for WireGuard
by the full Kbuild sublevel. The exported version code caps at .255.

Use the existing typed interface exclusions for the two MV31_2
variants. The ext4 signed return and VMK80xx change already match.
Compile and check packages for Kirin ARM64. No hardware tests.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.319-320.xz) SHA-256 `19feed8e31e18d16bb852e3e8774c5c5b46d7233541ec577ce8c9bcc05f2ecf3`

## 4.9.321 · Kirin 970 ARM64

Keep Telit LE910Cx 0x1250 scoped to ff/00/00 without replacing
the vendor tree's typed interface exclusions. Add only the missing
pSeries prototype. Preserve the 4.9 master notifier's ownership of
the peer notification count and recheck the budget after taking RTNL
to avoid consuming two credits for one notification.

Refresh the device-tree checksum at verification and after removing
the chosen property. Align modpost with the export section names and
drop the init-only Xen export. Verify the ChipIdea completion guard,
legacy VT font handling and dm-era drain on Kirin and optional builds.
No device or boot test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.320-321.xz) SHA-256 `fb86bab86f84f3fe6a7325075cc546df25aa1e7b947aeaf55e80eee8df047e9b`

## 4.9.322 · Kirin 970 ARM64

Leave the exact AX88179 receive fix already carried by the parent.
Merge six interface-scoped Telit DTR entries. Require sized synchronous
usbnet reads and reject nonempty writes without backing data.

Keep MPTCP's internal copy_skb_header wrapper over the new common export.
Port Xen frontend page bouncing without reviving the old timeout. Handle
grant holes using the removal bitmap, restore PV mmap failure cleanup and
clear stale flags on a later PV mapping. Account mapped pages only at
final teardown, without a second unmap dispatch. Xen is optional and off
on the phone. Defer later upstream partial grant accounting for review.
No device, Xen runtime or boot test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.321-322.xz) SHA-256 `c638d79b3ef241f546feb979bdbcb93aa749845e076ede13b139ebfd01ed24b4`

## 4.9.323 · Kirin 970 ARM64

Preserve the existing GRCAN node release. Retain RX URB references
on the shared gs_usb interface, drain callbacks before freeing coherent
buffers and unwind partially opened channels. Gate opens on the complete
channel table under RTNL and stop RX before destroying either channel.

Unwind XDMAC allocation failure through the existing IRQ restore label.
Balance DRA7 device lookups on success and error and let OF DMA release
the translated node only after a successful handoff. Check the usbnet
async buffer handoff, SLUB slow path TID updates, IDA guard and Cadence
probe cleanup. No device, DMA or boot test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.322-323.xz) SHA-256 `b5f2a83597317066899f329809dadc906172b466ac69bfd2e12b4a63a940810b`

## 4.9.324 · Kirin 970 ARM64

Place the ISB immediately after the ARM64 KPTI map and before
tramp_load_vectors. Keep Huawei's vector selection and FIQ dispatch.
With KPTI enabled in two object-only configurations, all 32 trampoline
slots in each gain one barrier without changing existing instructions.
The shipping defconfig stays unchanged.

Keep the pending DWC3 event through the final unmask write without
changing the vendor interrupt tasklet or suspended path. Retain the
stricter stereo limit already in .315, checked on both channels before
either write. Carry the fault retry, virtio sleep, network, serial and
codec changes. No device or boot test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.323-324.xz) SHA-256 `3b6be170244966d5b04f0bca2f95d0a4f440d0d45a1968e7cd5e6da0beb2d052`

## 4.9.325 · Kirin 970 ARM64

Follow upstream child reaping changes in both configurations of
security.h. Remove the corresponding obsolete task_wait entry in
Huawei's scanner. With the board configuration the compiled scanner
retains the previous 171 other entries in order. Keep SELinux enabled.

Commit PTY data under the port lock and migrate the in-tree flip
callers. The tty_schedule_flip export is gone. Recheck external
modules before deployment. Keep the Xen invalid-handle check and the
seven AX88179 TX ZLP settings, and carry the perf, Cadence, RTSX,
EEPROM, IPv4 and audio updates. No device or boot test.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.324-325.xz) SHA-256 `f4e62046fab09ce31a30a42fce1fe01b38373323406561b803f5a87723b9a3e5`

## 4.9.326 · Kirin 970 ARM64

Separate VSOCK connection and pending jobs, including the VMCI caller
and the socket declaration needed by the upstream rescheduling change.
Move delayed-work setup to construction and balance a replaced timeout.
Take the exact L2CAP lookup follow-up from the checked 4.9.327 increment
now so a failed reference cannot be returned as a match.

Return real SG requests or NULL while draining active requests during
detach. Keep Huawei's UFS variant probe (no equivalent phandle lookup)
and ION free helper (already checks references and returns an explicit
status). Retain the typed BPF getter, both accounting configurations,
the NFS reclaim retry and only the new Cirrus quirk.

Follow the AX88179 revert, USB deferred-work ordering, bounded HCD
giveback, ext4 inode space checks, SELinux label serialization and
initial stack canary ordering. This is a build candidate only.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.325-326.xz) SHA-256 `5e9f94259403db55a5decef91d6e74bbb104a596d00a976ff31f6845018a3dac`

## 4.9.327 · Kirin 970 ARM64

Map the ARM64 FDT writable only for early fixups, reserve it once
in setup, and restore the read-only mapping after scanning. Keep
Huawei's boot flow. Track anon_vma children and active VMAs separately
and flush PFN/mixed mappings before removing their reverse mapping.

Follow the HID raw close cleanup with wrap-aware indexing, matching
the driver reader and producer. Record the L2CAP lookup as already
applied in .326. Retain the .319 ARM scope and its documentation
notice. The four Intel-only x86 feature files lack the prerequisite
CPU reporting implementation and remain unchanged.

This is a Kirin 970 test build. No device boot or hardware validation
is implied.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.326-327.xz) SHA-256 `ee417c789f721ef88f5db8cee700e3eaaf17cf67e5f77ec2f48cfe272c651f10`

## 4.9.328 · Kirin 970 ARM64

Use the existing shared DWC3 shutdown path for removal and late probe
failure. Suspend and power off the PHYs before exiting them. Keep both
xHCI status polling and the controller start deadline. Match MV32 RMNET
with the local interface-zero reservation and keep the older interface
three masks. Retain the Icom descriptor quirk before generic ACM matches.

The s390 expoline table is absent from this ARM tree. There is no table
to align. Both driver-core deferred match paths keep their own return
semantics.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.327-328.xz) SHA-256 `7e534dd34f86293ade77109a1c0f558ca30924f6c64055001bddba125955f570`

## 4.9.329 · Kirin 970 ARM64

Apply the eight upstream file deltas as written. Walk the detached VMA
chain before freeing page tables, preserve omitted tracefs remount
options and keep shutdown cancellation ahead of RTNL in the tg3 driver.
Reset the MSM reader FIFO on open and keep the cc2520 underflow error.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.328-329.xz) SHA-256 `89d1ecc90d5aa8a0b8c07791be5cd49f68ce5b8ade0959d0f8575211fc6e61ce`

## 4.9.330 · Kirin 970 ARM64

Move gs_usb channel activation before the start message. On failure set
the channel to STOPPED before taking the existing 4.9.323 cleanup path.
Retain shared RX ownership and only count successful starts. Propagate
SLUB ID allocation errors through the vendor sysfs path. Check the scan
RCU grace period, team address lifetime and both serial DMA exits.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.329-330.xz) SHA-256 `43bd9407fb55284a0d553af107a6dde9c84f27068ae623f51ecb10283723ceb8`

## 4.9.331 · Kirin 970 ARM64

Move the 3b31cc533665 inline-data fix from the upstream 4.9 SEEK_DATA
hunk to ext4_direct_IO_write after fallback checks and before block
allocation. Preserve read and seek behavior and Android tracing.

Match TCP teardown in all Huawei MPTCP copies before cloning the master.
Pair RCU publication with lookup, preserve cwnd validation, check the
L2CAP reference and timer changes and drain deferred usbnet transfers.
Integrate only the new xpad IDs and vendor bindings into the shorter
table. This tree has no qcom_rpm-regulator.c, outside both profiles.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.330-331.xz) SHA-256 `1541eee6b7301e46c00b40c2224ca596fbc43d7f9e80814c537c05488c68597c`

## 4.9.332 · Kirin 970 ARM64

Append the AArch32 erratum capability at 25, retaining all local ARM64
assignments including DIC at 22. Apply the upstream compatibility-only
capability fixup after enumeration. Combine the SDIO nonstandard test
with Huawei's embedded-function ownership rule.

Check xHCI bandwidth list teardown, temporary kernfs references, HNS
registration failure, 802.15.4 bind and TCP SACK follow-ups.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.331-332.xz) SHA-256 `d1c971216e4da46d273054b9b6482040067b6c7491655dcff522a72a755cf124`

## 4.9.333 · Kirin 970 ARM64

Preserve Snow's x86 CPUID masks and apply the ECX change. For the
optional FEC driver, the 4.9 TSO helpers return an int. Keep mapping
failure nonzero until the submit loop stops, then report a consumed
packet at the outer boundary. Descriptor rollback remains a separate
pre-existing TODO on this non-Kirin path.

Check Bluetooth A2MP references and saved control state, Btrfs generation
widths, NFS slot teardown, ext4 inline migration and RED accounting.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.332-333.xz) SHA-256 `c9af8f53f7a03d9f6cef9ae4ead1b8e05cac05bad28d65ee75477d0daee6b92a`

## 4.9.334 · Kirin 970 ARM64

The Snow 9P cancel loop already restores IRQ state before callbacks.
Do not add a second unlock. Port nonblocking descriptors. Omit the
Marvell register clock release because this driver has no such clock.
Handle macvlan partial sources on the still-live port only, including
a shared port without destroying it.

Use the existing u-blox 90fa name and reserved-interface pointers.
Add seven serial matches and the Realforce quirk. Keep the AMD register
in the shared header for PM. Snow has no F10H_DECFG KVM cases to rename.
Check the fixed-channel filter, UART DMA, USB timer and write contexts.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.333-334.xz) SHA-256 `968ce74483cac1b7b706bd93b8a74bf12f1a2a64e5419773437ba7508a25470e`

## 4.9.335 · Kirin 970 ARM64

Keep Snow's 9P IRQ restore and set both queue states before callbacks.
Apply bounded sysctl parsing to both vendor integer handlers. Check the
ARM64 repeated vector setup, socket allocation cleanup, LE PSM limits, frame
reference handling and the default 16-bit IPv4 table order.

Do not replace the x86 suspend probe with feature-table enumeration.
Four feature definitions and the TSX controller are absent from this
inherited x86 tree. Leave its Kconfig and CPU feature inventory alone.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.334-335.xz) SHA-256 `bd58b860dfe0a7d075e09a6f1772411f402e2dd4de5a5684b4a5e758d74b0cf2`

## 4.9.336 · Kirin 970 ARM64

Adapt SDHCI clock restoration to Snow's HS200/HS400 presets and the
HiSilicon controller reset path. Preserve HC2 voltage selection, power
sequencing, PHY setup and both delay-measurement hooks. Check Xen netback
queue ownership, 6LoWPAN route references, NFC bounds, Ethernet accounting,
HID widths and ALSA callbacks.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.335-336.xz) SHA-256 `0c0bc8b868040dde9bce162a1d85cd88752291dda93b270107e772d1e834bb67`

## 4.9.337 · Kirin 970 ARM64

Retain the existing power supply cleanup and regulator module reference
balance. Drop the missing phandle reference. Include the older bounded
SNVS counter helpers and alarm synchronization required by this increment.
Use a balanced get_sync/put_noidle pair in the optional Tegra GIC probe.
The 4.9 PM header lacks pm_runtime_resume_and_get. Keep the original
success and child failure paths intact.

Return -ENODEV on invalid Broadcom revisions, as the 4.9 mapping API
reports success on zero. Leave the four ISDN free queues identical to
Linux 4.9.337. GCC 13 repeats 20 sk_buff_head sentinel diagnostics for
these optional objects on both trees. No board diagnostic is added.

Guard cache work cancellation on early constructor failures. Check HCI
completion, L2CAP response limits, UVC, ext4, TLB and signed attributes.

Freeze features here pending a separate, supervised hardware campaign.
Keep snow and the shipping power policy unchanged.

Build and source checks only. No device boot or hardware validation.

[Source](https://cdn.kernel.org/pub/linux/kernel/v4.x/incr/patch-4.9.336-337.xz) SHA-256 `f2e94ea4ada5824695d3277182f0fb8adc2c6fce1e71be7f7c4b43e0c34ae34e`
