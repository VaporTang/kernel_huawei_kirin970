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
