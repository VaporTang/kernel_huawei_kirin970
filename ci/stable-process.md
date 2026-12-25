# Snow stable port checks

Use one incremental kernel.org patch per port. Keep the downloaded checksum list independent of the patch. From the root of a clean branch, stage the resolved port, then run

    bash ci/stable-step.sh staged /path/patch-4.9.215-216.xz /path/sums

This checks adjacent versions, digest, file images and unique before/after contexts against Git objects even in sparse checkouts. Inspect every present, missing, ambiguous or extra source. Check the prerequisites of changed calls, structs and config symbols against the vendor tree. For each deliberate exception add one --reviewed path argument and record why in ci/stable.md. An obsolete exception also fails. A matching context alone cannot establish API compatibility.

Build that commit with snow.yml. Save the complete logs with gh run view RUN_ID --log. Before accepting the build and advancing, run

    bash ci/stable-step.sh logs previous.log current.log

An incomplete log or an increased count of any normalized warning fails. Investigate increases even if the total falls. Keep failed logs separately and compare the corrected build to the last accepted version. Verify artifact digest, package contents and embedded kernel configuration separately. These checks do not test boot or hardware operation.

# 中文说明

每个版本使用独立增量包和校验清单。暂存适配结果后运行上面的 staged 命令。逐项核对已提前移植、缺失、冲突及额外改动，检查新调用依赖的接口、结构体和配置。每个已审查的例外都要单独传入 --reviewed 路径，并在 ci/stable.md 记录理由。上下文匹配无法证明语义兼容。

完整构建后运行 logs 命令，对比上一轮通过的完整日志。任何警告次数增加或日志不完整都要暂停推进。修复后仍与上次通过的版本比较，并独立复核归档摘要、双包和内嵌配置。未覆盖实机启动和硬件行为。

## Diagnostic baseline / 诊断基线

Linux 4.9.224 changed the default warning flags. With the bundled Android GCC 4.9, build-snow.sh explicitly enables -Warray-bounds and -Wmaybe-uninitialized through KCFLAGS. Compare the first restored build with 4.9.223. Use the restored build for subsequent comparisons. If a patch changes compiler options, review removed diagnostics and compare with matching flags before counting a reduction as a fix.

4.9.224 调整了默认警告选项。维护构建通过 KCFLAGS 恢复随附 Android GCC 4.9 支持的上述两项诊断。首次恢复时以 4.9.223 为同口径基线，之后以恢复诊断的构建为基线。编译选项发生变化时应复查消失的警告，按相同选项重测后再判断问题是否已修复。

## GCC 13 on the experimental stable branch

Linux 4.9.254 requires GCC 5.1 or newer on ARM64. Use the Ubuntu 24.04 AArch64 GCC 13 and binutils packages listed in the README. Keep the kernel's compiler guard and the board configuration intact. A manual workflow at the compiler transition also builds the exact parent in its own clean worktree with the same compiler, flags and checks. Only the candidate packages are uploaded. Compare the two build steps separately. Keep the previous GCC 4.9 log as a toolchain comparison, including linker diagnostics.

The strict GCC 13 build of 4.9.253 promoted 163 diagnostics across 53 objects to errors. Each row of gcc13-legacy.tsv binds one object to a diagnostic location, group, SHA-256 of the source line, a NUL byte and the message, and a maximum count. The compiler runs with the original flags first. Only exact matches permit a retry of that object with the affected groups as warnings. The warnings must remain visible. Any unrecognized error, changed source line, higher count or changed diagnostic set on retry fails the build. Use python3 -B ci/test_snow_gcc13.py to exercise the guard. Retire entries as the underlying drivers are fixed. Do not regenerate the list to accept new failures.

## 实验分支的 GCC 13 构建

从 Linux 4.9.254 起，ARM64 要求 GCC 至少为 5.1。按 README 安装 Ubuntu 24.04 的 AArch64 GCC 13 和 binutils，保留编译器版本检查与设备配置。切换工具链的手动构建会在独立目录用同一套工具和参数重编父提交，只上传本次候选包。按构建步骤分开比较，旧版 GCC 4.9 日志用于核对工具链差异，包含链接器警告。

4.9.253 严格试编时有 53 个目标将 163 条既有诊断视为错误。清单逐项绑定目标、位置、类别、源码行与诊断内容的摘要以及次数上限。先按原始参数编译，仅当所有错误都精确匹配时才对该目标按类别重试。重试必须保留全部对应警告。新增错误、源码行变化、次数增加或重试时诊断集合变化都会阻止构建。修复驱动后应删减清单，不能为通过新构建而重新生成清单。

The board uses frame pointers. Disable GCC's additional unwind tables and select the SysV hash that this linker script discards with the dynamic symbols. Verify the final ELF still has an executable CFC section and relocation records. Keep the three binutils LOAD permission warnings visible. The old ARM64 script uses a single load segment. Actual page permissions need hardware verification.

设备启用帧指针。构建时关闭发行版额外产生的栈展开表，并选择本树链接脚本随动态符号表一起丢弃的 SysV 哈希格式。检查最终 ELF 的 CFC 可执行段和重定位表。旧版 ARM64 链接脚本使用单个加载段，保留 binutils 的三条权限警告。实际页权限需要在设备端另行核验。
