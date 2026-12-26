cript>
    <script id="Level">

        var allPartsUnlocked = false
        var level = 0
        var levelPercentThroughSet = false
        var levelPercentThrough = 0

        function filterPartsForLevel() {

            level = 0
            var levelString = document.getElementById('formLevel').inputLevel.value
            if (levelString != "" && !isNaN(Number(levelString))) {
                level = Number(levelString)
            }

            levelPercentThroughSet = false
            levelPercentThrough = 0
            var levelPercentThroughString = document.getElementById('formLevel').inputLevelPercentThrough.value
            if (levelPercentThroughString != "" && !isNaN(Number(levelPercentThroughString))) {
                levelPercentThroughSet = true
                levelPercentThrough = Number(levelPercentThroughString)
            }

            setData()
            setListOptions()
            setSelectOptions()
            updateMoboOptionsBuildUpgrader()
        }
        function isLevelSet() {
            return allPartsUnlocked || level > 0
        }
    </script>
    <script id="Data Manipulation">
        // By default, do not use HEM parts
        var includeHemParts = false

        // By default, do not include parts that are not in the shop
        var includePartsNotInShop = false

        // This data will be used by tools for Career jobs (checks Level)
        var data3DMark
        // This data will be used for the 3D Mark Calculator (does not check Level)
        var data

        function setData() {
            loadData(true)
            loadData(false)
        }
        function loadData(loadingFor3DMark) {
            myData = {
                "cpus": {},
                "gpus": {},
                "mobos": {},
                "rams": {},
                "ramSpeeds": {},
                "pcCases": {},
                "storages": {}
            }
            for (cpu in sourceData.cpus) {
                if ((includeHemParts || !sourceData.cpus[cpu].isHEMPart) &&
                    (includePartsNotInShop || sourceData.cpus[cpu].inShop == "Yes") &&
                    (loadingFor3DMark || partIsUnlocked(sourceData.cpus[cpu].level, sourceData.cpus[cpu].levelPercentThrough))) {
                    myData.cpus[cpu] = sourceData.cpus[cpu]
                }
            }
            for (gpu in sourceData.gpus) {
                if ((includeHemParts || !sourceData.gpus[gpu].isHEMPart) &&
                    (includePartsNotInShop || sourceData.gpus[gpu].inShop == "Yes") &&
                    (loadingFor3DMark || partIsUnlocked(sourceData.gpus[gpu].level, sourceData.gpus[gpu].levelPercentThrough))) {
                    myData.gpus[gpu] = sourceData.gpus[gpu]
                }
            }
            for (mobo in sourceData.mobos) {
                if ((includeHemParts || !sourceData.mobos[mobo].isHEMPart) &&
                    (includePartsNotInShop || sourceData.mobos[mobo].inShop == "Yes") &&
                    (loadingFor3DMark || partIsUnlocked(sourceData.mobos[mobo].level, sourceData.mobos[mobo].levelPercentThrough))) {
                    myData.mobos[mobo] = sourceData.mobos[mobo]
                }
            }
            for (ram in sourceData.rams) {
                if ((includeHemParts || !sourceData.rams[ram].isHEMPart) &&
                    (includePartsNotInShop || sourceData.rams[ram].inShop == "Yes") &&
                    (loadingFor3DMark || partIsUnlocked(sourceData.rams[ram].level, sourceData.rams[ram].levelPercentThrough))) {
                    myData.rams[ram] = sourceData.rams[ram]
                }
            }

            if (includeHemParts) {
                myData.ramSpeeds = sourceData.ramSpeeds["HEM"]
            } else {
                myData.ramSpeeds = sourceData.ramSpeeds["Base"]
            }

            for (pcCase in sourceData.pcCases) {
                if ((includeHemParts || !sourceData.pcCases[pcCase].isHEMPart) &&
                    (includePartsNotInShop || sourceData.pcCases[pcCase].inShop == "Yes") &&
                    (loadingFor3DMark || partIsUnlocked(sourceData.pcCases[pcCase].level, sourceData.pcCases[pcCase].levelPercentThrough))) {
                    myData.pcCases[pcCase] = sourceData.pcCases[pcCase]
                }
            }
            for (storage in sourceData.storages) {
                if ((includeHemParts || !sourceData.storages[storage].isHEMPart) &&
                    (includePartsNotInShop || sourceData.storages[storage].inShop == "Yes") &&
                    (loadingFor3DMark || partIsUnlocked(sourceData.storages[storage].level, sourceData.storages[storage].levelPercentThrough))) {
                    myData.storages[storage] = sourceData.storages[storage]
                }
            }

            if (loadingFor3DMark) {
                data3DMark = myData
            } else {
                data = myData
            }
        }

        function partIsUnlocked(partLevel, partLevelPercentThrough) {
            if (allPartsUnlocked) {
                return true
            }
            else if (level == 0) {
                return true
            }
            else if (level < partLevel) {
                return false
            }
            else if (level > partLevel) {
                return true
            }
            else if (!levelPercentThroughSet) {
                return true
            }
            else if (levelPercentThrough < partLevelPercentThrough) {
                return false
            }
            else if (levelPercentThrough >= partLevelPercentThrough) {
                return true
            }
            else {
                return false
            }
        }

        // Set the data on first load
        setData()
    </script>

    <script id="Calculations - Ram Speeds">
        function getRamSpeedXMP(ramSpeed, mobo) {
            var ramSpeedXMP = 0
            for (var memorySpeedStep of myData.mobos[mobo].memorySpeedSteps) {
                if ((ramSpeedXMP == 0) ||
                    (memorySpeedStep <= ramSpeed)
                ) {
                    ramSpeedXMP = memorySpeedStep
                }
                else {
                    break
                }
            }
            return ramSpeedXMP
        }
    </script>
    <script id="Calculations - Scores">
        function getCpuScoreOC(myData, cpu, frequency, ramChannel, ramSpeed) {
            return Math.floor(
                (
                    (myData.cpus[cpu].coreClockMultiplier * frequency) +
                    (myData.cpus[cpu].memChannelsMultiplier * ramChannel) +
                    (myData.cpus[cpu].memClockMultiplier * ramSpeed) +
                    (myData.cpus[cpu].finalAdjustment)
                ) * 298
            )
        }
        function getCpuScore(myData, cpu, ramChannel, ramSpeed) {
            return getCpuScoreOC(myData, cpu, myData.cpus[cpu].frequency, ramChannel, ramSpeed)
        }
        function getGpuScoreOC(myData, gpu, gpuCount, coreFrequency, memFrequency) {
            var gt1CoreClockMultiplier
            var gt1MemClockMultiplier
            var gt1BenchmarkAdjustment
            var gt2CoreClockMultiplier
            var gt2MemClockMultiplier
            var gt2BenchmarkAdjustment

            if (gpuCount == "1") {
                gt1CoreClockMultiplier = myData.gpus[gpu].GT1SingleCoreClockMultiplier
                gt1MemClockMultiplier = myData.gpus[gpu].GT1SingleMemClockMultiplier
                gt1BenchmarkAdjustment = myData.gpus[gpu].GT1SingleBenchmarkAdjustment
                gt2CoreClockMultiplier = myData.gpus[gpu].GT2SingleCoreClockMultiplier
                gt2MemClockMultiplier = myData.gpus[gpu].GT2SingleMemClockMultiplier
                gt2BenchmarkAdjustment = myData.gpus[gpu].GT2SingleBenchmarkAdjustment
            } else if (gpuCount == "2") {
                gt1CoreClockMultiplier = myData.gpus[gpu].GT1DualCoreClockMultiplier
                gt1MemClockMultiplier = myData.gpus[gpu].GT1DualMemClockMultiplier
                gt1BenchmarkAdjustment = myData.gpus[gpu].GT1DualBenchmarkAdjustment
                gt2CoreClockMultiplier = myData.gpus[gpu].GT2DualCoreClockMultiplier
                gt2MemClockMultiplier = myData.gpus[gpu].GT2DualMemClockMultiplier
                gt2BenchmarkAdjustment = myData.gpus[gpu].GT2DualBenchmarkAdjustment
            }

            return Math.floor(
                164 /
                (
                    (
                        0.5 /
                        (
                            (gt1CoreClockMultiplier * coreFrequency) +
                            (gt1MemClockMultiplier * memFrequency) +
                            (gt1BenchmarkAdjustment)
                        )
                    ) +
                    (
                        0.5 /
                        (
                            (gt2CoreClockMultiplier * coreFrequency) +
                            (gt2MemClockMultiplier * memFrequency) +
                            (gt2BenchmarkAdjustment)
                        )
                    )
                )
            )
        }
        function getGpuScore(myData, gpu, gpuCount) {
            if (gpuCount == "1") {
                return myData.gpus[gpu].singleGPUGraphicsScore
            } else if (gpuCount == "2") {
                return myData.gpus[gpu].doubleGPUGraphicsScore
            }
        }
        function getSystemScore(cpuScore, gpuScore) {
            return Math.floor(
                1 /
                (
                    (0.85 / gpuScore) +
                    (0.15 / cpuScore)
                )
            )
        }
    </script>
    <script id="Calculations - Watts">
        function getSystemWattsExactParts(myData, cpu, gpu1, gpu2) {
            var systemWatts = 30
            if (cpu != "" && myData.cpus[cpu] != null) {
                systemWatts += myData.cpus[cpu].wattage
            }
            if (gpu1 != "" && myData.gpus[gpu1] != null) {
                systemWatts += myData.gpus[gpu1].wattage
            }
            if (gpu2 != "" && myData.gpus[gpu2] != null) {
                systemWatts += myData.gpus[gpu2].wattage
            }
            return systemWatts
        }
        function getSystemWatts(myData, cpu, gpu, gpuCount) {
            return getSystemWattsExactParts(myData, cpu, gpu, gpuCount == 2 ? gpu : "")
        }
    </script>

    <script id="Part Compatibility Checks">
        function caseSupportsMobo(pcCase, mobo) {
            if (
                pcCase == "" ||
                mobo == "" ||
                data.pcCases[pcCase] == null ||
                data.mobos[mobo] == null
            ) {
                return false
            } else {
                return data.pcCases[pcCase].motherboardSize.includes(data.mobos[mobo].motherboardSize)
            }
        }
        function caseSupportsGpu(pcCase, gpu, gpuCount) {
            if (
                pcCase == "" ||
                gpu == "" ||
                data.pcCases[pcCase] == null ||
                data.gpus[gpu] == null
            ) {
                return false
            } else {
                return (
                    data.pcCases[pcCase].maxGpuLength >= data.gpus[gpu].length &&
                    (
                        gpuCount == 1 ||
                        data.gpus[gpu].realSlotSize <= 2 ||
                        data.pcCases[pcCase].motherboardSize.includes("S-ATX")
                    )
                )
            }
        }
        function cpuSupportsGpu(cpu, gpu) {
            if (
                cpu == "" ||
                gpu == "" ||
                data.cpus[cpu] == null ||
                data.gpus[gpu] == null
            ) {
                return false
            } else {

                // HEM X-Way GPUs - Check compatibility
                // HEM Discord has Pinned Messages describing the compatibility

                var performXWayCheck = false
                var xWaySockets
                if (data.gpus[gpu].isHEMPart) {

                    // 2-way
                    if (data.gpus[gpu].partName.toUpperCase().includes("(2-WAY)")) {
                        performXWayCheck = true
                        xWaySockets = [
                            "LGA 2011-V3",
                            "LGA 2066",
                            "LGA 2566",
                            "LGA 3647-V1",
                            "LGA 3647-V3",
                            "LGA 3647-V3 (2P)",
                            "LGA 3647-V3 (4P)",
                            "LGA 3647-V3 (8P)",
                            "LGA 4189",
                            "LGA 4189 (2P)",
                            "LGA 4926",
                            "LGA 4926 (2P)",
                            "LGA 5903",
                            "LGA 5903 (2P)",
                            "SP3r1",
                            "SP3r1 (2P)",
                            "SP3r2",
                            "SP3r2 (2P)",
                            "SP6",
                            "SP6 (2P)",
                            "TR4",
                            "sTRX4"
                        ]
                    }

                    // 4-way
                    else if (data.gpus[gpu].partName.toUpperCase().includes("(4-WAY)")) {
                        performXWayCheck = true
                        xWaySockets = [
                            "LGA 3647-V3 (2P)",
                            "LGA 3647-V3 (4P)",
                            "LGA 3647-V3 (8P)",
                            "LGA 4189 (2P)",
                            "LGA 4926 (2P)",
                            "LGA 5903 (2P)",
                            "SP3r1 (2P)",
                            "SP3r2 (2P)",
                            "SP6 (2P)"
                        ]
                    }

                    // 6-way
                    else if (data.gpus[gpu].partName.toUpperCase().includes("(6-WAY)")) {
                        performXWayCheck = true
                        xWaySockets = [
                            "LGA 3647-V3 (2P)",
                            "LGA 3647-V3 (4P)",
                            "LGA 3647-V3 (8P)",
                            "LGA 4189 (2P)",
                            "LGA 4926 (2P)",
                            "LGA 5903 (2P)",
                            "SP3r1 (2P)",
                            "SP3r2 (2P)",
                            "SP6 (2P)"
                        ]
                    }

                    // 8-way
                    else if (data.gpus[gpu].partName.toUpperCase().includes("(8-WAY)")) {
                        performXWayCheck = true
                        xWaySockets = [
                            "LGA 3647-V3 (4P)",
                            "LGA 3647-V3 (8P)"
                        ]
                    }
                }

                if ((performXWayCheck) &&
                    (!xWaySockets.includes(data.cpus[cpu].cpuSocket))) {
                    return false
                }

                return true
            }
        }
        function moboSupportsM2(mobo, m2) {
            if (
                mobo == "" ||
                m2 == "" ||
                data.mobos[mobo] == null ||
                data.storages[m2] == null
            ) {
                return false
            } else {
                return data.mobos[mobo].m2Slots > 0 && (data.storages[m2].includesHeatsink != "Yes" || data.mobos[mobo].m2SlotsSupportingHeatsinks > 0)
            }
        }
        function moboSupportsCpu(mobo, cpu) {
            if (
                mobo == "" ||
                cpu == "" ||
                data.mobos[mobo] == null ||
                data.cpus[cpu] == null
            ) {
                return false
            } else {
                var socket1 = data.mobos[mobo].cpuSocket
                var socket2 = data.cpus[cpu].cpuSocket
                return (

                    (socket1 == "LGA 1151 (Skylake)" && socket2 == "LGA 1151 (Kaby Lake)") ||
                    (socket2 == "LGA 1151 (Skylake)" && socket1 == "LGA 1151 (Kaby Lake)") ||

                    (socket1 == "SP3r1" && socket2 == "SP3r2") ||
                    (socket2 == "SP3r1" && socket1 == "SP3r2") ||

                    (socket1 == "SP3r1 (2P)" && socket2 == "SP3r2 (2P)") ||
                    (socket2 == "SP3r1 (2P)" && socket1 == "SP3r2 (2P)") ||

                    (socket1 == socket2)
                )
            }
        }
        function moboSupportsGpu(mobo, gpu, gpuCount) {
            if (
                mobo == "" ||
                gpu == "" ||
                data.mobos[mobo] == null ||
                data.gpus[gpu] == null
            ) {
                return false
            } else {

                // HEM X-Way GPUs - Check compatibility
                // HEM Discord has Pinned Messages describing the compatibility

                var performXWayCheck = false
                if (data.gpus[gpu].isHEMPart) {

                    // 2-way
                    if (data.gpus[gpu].partName.toUpperCase().includes("(2-WAY)")) {
                        performXWayCheck = true
                    }

                    // 4-way
                    else if (data.gpus[gpu].partName.toUpperCase().includes("(4-WAY)")) {
                        performXWayCheck = true
                    }

                    // 6-way
                    else if (data.gpus[gpu].partName.toUpperCase().includes("(6-WAY)")) {
                        performXWayCheck = true
                    }

                    // 8-way
                    else if (data.gpus[gpu].partName.toUpperCase().includes("(8-WAY)")) {
                        performXWayCheck = true
                    }
                }

                if (performXWayCheck) {
                    var xWayMotherboardSizes = [
                        "S-ATX",
                        "E-ATX",
                        "SSI-EEB"
                    ]
                    if (!xWayMotherboardSizes.includes(data.mobos[mobo].motherboardSize)) {
                        return false
                    }
                }

                if (gpuCount == 1) {
                    return true
                } else if (gpuCount == 2) {
                    if (
                        data.mobos[mobo].dualGpuMaxSlotSize == null ||
                        data.mobos[mobo].dualGpuMaxSlotSize < data.gpus[gpu].realSlotSize
                    ) {
                        return false
                    } else {
                        var gpuMultiGpu = data.gpus[gpu].multiGPU
                        if (gpuMultiGpu == "SLI") {
                            return data.mobos[mobo].supportSLI == "Yes"
                        } else if (gpuMultiGpu == "CrossFire") {
                            return data.mobos[mobo].supportCrossfire == "Yes"
                        } else {
                            return false
                        }
                    }
                } else {
                    return false
                }
            }
        }
        function moboSupportsRamType(mobo, ram) {
            if (
                mobo == "" ||
                ram == "" ||
                data.mobos[mobo] == null ||
                data.rams[ram] == null
            ) {
                return false
            } else {
                return data.mobos[mobo].ramType == data.rams[ram].ramType
            }
        }
        function moboSupportsRamCount(mobo, ramCount) {
            if (
                mobo == "" ||
                data.mobos[mobo] == null
            ) {
                return false
            } else {
                return data.mobos[mobo].ramSlots >= ramCount
            }
        }
    </script>

    <script id="Options - Get">
        function getCaseOptions() {
            var pcCases = new Array()
            for (pcCase in data.pcCases) {
                pcCases.push(data.pcCases[pcCase].fullName)
            }
            pcCases =
                pcCases.sort(function (a, b) {
                    return a.toLowerCase().localeCompare(b.toLowerCase());
                })
            var options = '';
            for (var i = 0; i < pcCases.length; i++) {
                options += '<option value="' + pcCases[i] + '" />'
            }
            return options
        }
        function getMoboOptions(preselectedValue) {
            var mobos = new Array()
            for (mobo in data.mobos) {
                mobos.push(data.mobos[mobo].fullName)
            }
            mobos =
                mobos.sort(function (a, b) {
                    return a.toLowerCase().localeCompare(b.toLowerCase());
                })
            var options = '';
            for (var i = 0; i < mobos.length; i++) {
                options += '<option' + (mobos[i] == preselectedValue ? ' selected' : '') + '>' + mobos[i] + '</option>'
            }
            return options
        }
        function getStorageM2Options() {
            var storageM2s = new Array()
            for (storage in data.storages) {
                if (data.storages[storage].type == "M2") {
                    storageM2s.push(data.storages[storage].fullName)
                }
            }
            storageM2s =
                storageM2s.sort(function (a, b) {
                    return a.toLowerCase().localeCompare(b.toLowerCase());
                })
            var options = '';
            for (var i = 0; i < storageM2s.length; i++) {
                options += '<option value="' + storageM2s[i] + '" />'
            }
            return options
        }
        function getCpuOptions(myData) {
            var cpus = new Array()
            for (cpu in myData.cpus) {
                cpus.push(myData.cpus[cpu].fullName)
            }
            cpus =
                cpus.sort(function (a, b) {
                    return a.toLowerCase().localeCompare(b.toLowerCase());
                })
            var options = '';
            for (var i = 0; i < cpus.length; i++) {
                options += '<option value="' + cpus[i] + '" />'
            }
            return options
        }
        function getCpuSocketSortValue(cpuSocket) {
            var value
            switch (cpuSocket) {

                // In Base Game
                case "AM4":
                    value = 1
                    break
                case "TR4":
                    value = 2
                    break
                case "sTRX4":
                    value = 3
                    break
                case "LGA 1151 (Skylake)":
                    value = 4
                    break
                case "LGA 1151 (Kaby Lake)":
                    value = 5
                    break
                case "LGA 1151 (Coffee Lake)":
                    value = 6
                    break
                case "LGA 1200":
                    value = 7
                    break
                case "LGA 2066":
                    value = 8
                    break

                // HEM - AMD
                case "SP3r1":
                    value = 9
                    break
                case "SP3r1 (2P)":
                    value = 10
                    break
                case "SP3r2":
                    value = 11
                    break
                case "SP3r2 (2P)":
                    value = 12
                    break
                case "SP6":
                    value = 13
                    break
                case "SP6 (2P)":
                    value = 14
                    break

                // HEM - Intel
                case "LGA 2566":
                    value = 15
                    break
                case "LGA 3647-V1":
                    value = 16
                    break
                case "LGA 3647-V3":
                    value = 17
                    break
                case "LGA 3647-V3 (2P)":
                    value = 18
                    break
                case "LGA 3647-V3 (4P)":
                    value = 19
                    break
                case "LGA 3647-V3 (8P)":
                    value = 20
                    break
                case "LGA 4189":
                    value = 21
                    break
                case "LGA 4189 (2P)":
                    value = 22
                    break
                case "LGA 5903":
                    value = 23
                    break
                case "LGA 5903 (2P)":
                    value = 24
                    break

                // HEM - Ampere
                case "LGA 4926":
                    value = 25
                    break
                case "LGA 4926 (2P)":
                    value = 26
                    break

                // Default
                default:
                    value = 200
                    break
            }
            return value
        }
        function getCpuSocketOptions(includeAnyOption) {
            var cpuSockets = new Array()
            for (cpu in data.cpus) {
                if (!cpuSockets.includes(data.cpus[cpu].cpuSocket)) {
                    cpuSockets.push(data.cpus[cpu].cpuSocket)
                }
            }
            cpuSockets =
                cpuSockets.sort(function (a, b) {
                    return getCpuSocketSortValue(a) > getCpuSocketSortValue(b)
                });

            var options = '';
            if (includeAnyOption) {
                options += '<option value="Any" selected>Any</option>'
            }

            var optionText = new Array()
            for (var i = 0; i < cpuSockets.length; i++) {
                value = cpuSockets[i]
                var name
                switch (value) {

                    // In Base Game
                    case "AM4":
                        name = "AMD - AM4 (Ryzen)"
                        break
                    case "TR4":
                        name = "AMD - TR4 (1st/2nd Gen Threadripper)"
                        break
                    case "sTRX4":
                        name = "AMD - sTRX4 (3rd+ Gen Threadripper)"
                        break
                    case "LGA 1151 (Skylake)":
                        name = "Intel - LGA 1151 (Skylake)"
                        break
                    case "LGA 1151 (Kaby Lake)":
                        name = "Intel - LGA 1151 (Kaby Lake)"
                        break
                    case "LGA 1151 (Coffee Lake)":
                        name = "Intel - LGA 1151 (Coffee Lake)"
                        break
                    case "LGA 1200":
                        name = "Intel - LGA 1200"
                        break
                    case "LGA 2066":
                        name = "Intel - LGA 2066 (X-Series)"
                        break

                    // HEM - AMD
                    case "SP3r1":
                        name = "[HEM] AMD - SP3r1"
                        break
                    case "SP3r1 (2P)":
                        name = "[HEM] AMD - SP3r1 - 2 Processors"
                        break
                    case "SP3r2":
                        name = "[HEM] AMD - SP3r2"
                        break
                    case "SP3r2 (2P)":
                        name = "[HEM] AMD - SP3r2 - 2 Processors"
                        break
                    case "SP6":
                        name = "[HEM] AMD - SP6"
                        break
                    case "SP6 (2P)":
                        name = "[HEM] AMD - SP6 - 2 Processors"
                        break

                    // HEM - Intel
                    case "LGA 2566":
                        name = "[HEM] Intel - LGA 2566"
                        break
                    case "LGA 3647-V1":
                        name = "[HEM] Intel - LGA 3647-V1"
                        break
                    case "LGA 3647-V3":
                        name = "[HEM] Intel - LGA 3647-V3"
                        break
                    case "LGA 3647-V3 (2P)":
                        name = "[HEM] Intel - LGA 3647-V3 - 2 Processors"
                        break
                    case "LGA 3647-V3 (4P)":
                        name = "[HEM] Intel - LGA 3647-V3 - 4 Processors"
                        break
                    case "LGA 3647-V3 (8P)":
                        name = "[HEM] Intel - LGA 3647-V3 - 8 Processors"
                        break
                    case "LGA 4189":
                        name = "[HEM] Intel - LGA 4189"
                        break
                    case "LGA 4189 (2P)":
                        name = "[HEM] Intel - LGA 4189 - 2 Processors"
                        break
                    case "LGA 5903":
                        name = "[HEM] Intel - LGA 5903"
                        break
                    case "LGA 5903 (2P)":
                        name = "[HEM] Intel - LGA 5903 - 2 Processors"
                        break

                    // HEM - Ampere
                    case "LGA 4926":
                        name = "[HEM] Ampere - LGA 4926"
                        break
                    case "LGA 4926 (2P)":
                        name = "[HEM] Ampere - LGA 4926 - 2 Processors"
                        break

                    // Default
                    default:
                        name = "MISSING NAME: " + value
                        break
                }
                optionText.push('<option value="' + value + '">' + name + '</option>')
            }
            for (var i = 0; i < optionText.length; i++) {
                options += optionText[i]
            }

            return options
        }
        function getGpuOptions(myData) {
            var gpus = new Array()
            for (gpu in myData.gpus) {
                gpus.push(myData.gpus[gpu].fullName)
            }
            gpus =
                gpus.sort(function (a, b) {
                    return a.toLowerCase().localeCompare(b.toLowerCase());
                })
            var options = '';
            for (var i = 0; i < gpus.length; i++) {
                options += '<option value="' + gpus[i] + '" />'
            }
            return options
        }
        function getRamOptions(myData, preselectedValue) {
            var ramSpeeds = new Array()
            var motherboardSpeedSteps
            for (mobo in myData.mobos) {
                motherboardSpeedSteps = myData.mobos[mobo].memorySpeedSteps
                for (var i = 0; i < motherboardSpeedSteps.length; i++) {
                    if (!ramSpeeds.includes(myData.mobos[mobo].memorySpeedSteps[i])) {
                        ramSpeeds.push(myData.mobos[mobo].memorySpeedSteps[i])
                    }
                }
            }
            ramSpeeds =
                ramSpeeds.sort()
            var options = '';
            for (var i = 0; i < ramSpeeds.length; i++) {
                options += '<option' + (ramSpeeds[i] == preselectedValue ? ' selected' : '') + '>' + ramSpeeds[i] + '</option>'
            }
            return options
        }
    </script>
    <script id="Options - Update - Ram">
        function getCpuSocketForRamSpeeds(cpuSocket) {
            var cpuSocketForRamSpeeds

            if (cpuSocket == "LGA 1151 (Skylake)") {
                cpuSocketForRamSpeeds = "LGA 1151 V1"
            } else if (cpuSocket == "LGA 1151 (Kaby Lake)") {
                cpuSocketForRamSpeeds = "LGA 1151 V1"

            } else if (cpuSocket == "LGA 1151 (Coffee Lake)") {
                cpuSocketForRamSpeeds = "LGA 1151 V2"

            } else if (cpuSocket == "SP3r1") {
                cpuSocketForRamSpeeds = "SP3"
            } else if (cpuSocket == "SP3r2") {
                cpuSocketForRamSpeeds = "SP3"

            } else if (cpuSocket == "SP3r1 (2P)") {
                cpuSocketForRamSpeeds = "SP3 (2P)"
            } else if (cpuSocket == "SP3r2 (2P)") {
                cpuSocketForRamSpeeds = "SP3 (2P)"

            } else {
                cpuSocketForRamSpeeds = cpuSocket
            }

            return cpuSocketForRamSpeeds
        }
        function updateRamSpeedOptions(myData, cpu, ramSpeedList) {
            var cpuRamSpeedList =
                myData.ramSpeeds[getCpuSocketForRamSpeeds(myData.cpus[cpu].cpuSocket)]
            for (i = 0; i < ramSpeedList.options.length; i++) {
                if (!cpuRamSpeedList[ramSpeedList.options[i].value]) {
                    ramSpeedList.options[i].style.display = 'none'
                } else {
                    ramSpeedList.options[i].style.display = 'block'
                }
            }
        }
        function updateRamSpeedOptions3DMark() {
            var form = document.getElementById('form3DMarkScoreCalculator')
            updateRamSpeedOptions(
                data3DMark,
                form.input3DMarkCpu.value,
                form.select3DMarkRamSpeed
            )
        }
        function updateRamChannelOptions(myData, cpu, ramChannelList) {
            for (i = 0; i < ramChannelList.options.length; i++) {
                if (ramChannelList.options[i].value <= myData.cpus[cpu].maxMemoryChannels) {
                    ramChannelList.options[i].style.display = "block"
                } else {
                    ramChannelList.options[i].style.display = "none"
                }
            }
        }
        function updateRamChannelOptions3DMark() {
            var form = document.getElementById('form3DMarkScoreCalculator')
            updateRamChannelOptions(
                data3DMark,
                form.input3DMarkCpu.value,
                form.select3DMarkRamChannel
            )
        }
    </script>
    <script id="Options - Update - Mobo">
        function updateMoboOptions(moboList, pcCase, m2, cpu, gpu, gpuCount) {
            var show
            for (moboOption in moboList.options) {
                if (moboOption == "length" || moboOption == "selectedIndex" || moboOption == "add" || moboOption == "remove" || moboOption == "item" || moboOption == "namedItem") {
                    continue
                }

                mobo = moboList.options[moboOption].innerHTML
                show = false
                if (
                    (pcCase == "" || (data.pcCases[pcCase] != null && caseSupportsMobo(pcCase, mobo))) &&
                    (moboSupportsCpu(mobo, cpu)) &&
                    (moboSupportsGpu(mobo, gpu, gpuCount)) &&
                    (m2 == "" || (data.storages[m2] != null && moboSupportsM2(mobo, m2)))
                ) {
                    show = true
                }
                moboList.options[moboOption].style.display = (show ? "block" : "none")
            }
        }
        function updateMoboOptionsBuildUpgrader() {
            var form = document.getElementById('formBuildUpgrader')
            updateMoboOptions(
                form.selectBuildUpgraderOriginalSystemMobo,
                form.inputBuildUpgraderOriginalSystemCase.value,
                form.inputBuildUpgraderOriginalSystemM2.value,
                form.inputBuildUpgraderOriginalSystemCpu.value,
                form.inputBuildUpgraderOriginalSystemGpu.value,
                form.selectBuildUpgraderOriginalSystemGpuCount.value
            )
        }
        function updateMoboOptions2(moboList, pcCase, m2, cpu, gpu1, gpu2) {
            if ((data.cpus[cpu] == null) ||
                (gpu1 == "" && gpu2 == "") ||
                (gpu1 != "" && data.gpus[gpu1] == null) ||
                (gpu2 != "" && data.gpus[gpu2] == null)) {
                return false
            }

            var gpuCount = 0
            var gpu
            if (gpu1 != "") {
                gpuCount += 1
                gpu = gpu1
            }
            if (gpu2 != "") {
                gpuCount += 1
                gpu = gpu2
            }

            updateMoboOptions(moboList, pcCase, m2, cpu, gpu, gpuCount)
        }
        function updateMoboOptionsPartReplacer() {
            var form = document.getElementById('formPartReplacer')
            updateMoboOptions2(
                form.inputPartReplacerOriginalSystemMobo,
                form.inputPartReplacerOriginalSystemCase.value,
                form.inputPartReplacerOriginalSystemM2.value,
                form.inputPartReplacerOriginalSystemCpu.value,
                form.inputPartReplacerOriginalSystemGpu1.value,
                form.inputPartReplacerOriginalSystemGpu2.value
            )
        }
    </script>
    <script id="Options - Set">
        var settingOptionsOnLoad = true
        function setListOptions() {
            document.getElementById('listCases').innerHTML = getCaseOptions()
            document.getElementById('listCpus').innerHTML = getCpuOptions(data)
            document.getElementById('listCpus3DMark').innerHTML = getCpuOptions(data3DMark)
            document.getElementById('listGpus').innerHTML = getGpuOptions(data)
            document.getElementById('listGpus3DMark').innerHTML = getGpuOptions(data3DMark)
            document.getElementById('listMobos').innerHTML = getMoboOptions("")
            document.getElementById('listStorageM2s').innerHTML = getStorageM2Options()
        }
        function setSelectOptions() {
            x1 = document.getElementById('form3DMarkScoreCalculator').select3DMarkRamSpeed.value
            document.getElementById('form3DMarkScoreCalculator').select3DMarkRamSpeed.innerHTML = getRamOptions(data3DMark, (settingOptionsOnLoad ? 2133 : 0))
            if (!settingOptionsOnLoad) {
                document.getElementById('form3DMarkScoreCalculator').select3DMarkRamSpeed.value = x1
            }

            x2 = document.getElementById('formBuildMaker').selectBuildMakerCpuSocket.value
            document.getElementById('formBuildMaker').selectBuildMakerCpuSocket.innerHTML = getCpuSocketOptions(true)
            if (!settingOptionsOnLoad) {
                document.getElementById('formBuildMaker').selectBuildMakerCpuSocket.value = x2
            }

            x3 = document.getElementById('formBuildUpgrader').selectBuildUpgraderOriginalSystemRamSpeed.value
            document.getElementById('formBuildUpgrader').selectBuildUpgraderOriginalSystemRamSpeed.innerHTML = getRamOptions(data, (settingOptionsOnLoad ? 2133 : 0))
            if (!settingOptionsOnLoad) {
                document.getElementById('formBuildUpgrader').selectBuildUpgraderOriginalSystemRamSpeed.value = x3
            }

            x4 = document.getElementById('formBuildUpgrader').selectBuildUpgraderOriginalSystemMobo.value
            document.getElementById('formBuildUpgrader').selectBuildUpgraderOriginalSystemMobo.innerHTML = getMoboOptions(settingOptionsOnLoad ? "Mortoni H170 Mtech" : "")
            if (!settingOptionsOnLoad) {
                document.getElementById('formBuildUpgrader').selectBuildUpgraderOriginalSystemMobo.value = x4
            }

            x5 = document.getElementById('formPartReplacer').inputPartReplacerOriginalSystemMobo.value
            document.getElementById('formPartReplacer').inputPartReplacerOriginalSystemMobo.innerHTML = getMoboOptions("")
            if (!settingOptionsOnLoad) {
                document.getElementById('formPartReplacer').inputPartReplacerOriginalSystemMobo.value = x5
            }
        }

        // Set Options on first load
        setListOptions()
        setSelectOptions()

        // Update some Options on first load
        updateMoboOptionsBuildUpgrader()

        // Store that we set them
        settingOptionsOnLoad = false
    </script>

    <script id="Data Arrays - Parts">
        function getMobos() {
            var mobos = []
            for (mobo in data.mobos) {
                mobos.push({
                    "fullName": data.mobos[mobo].fullName,
                    "price": data.mobos[mobo].price
                })
            }
            return mobos
        }
        function getCases() {
            var pcCases = []
            for (pcCase in data.pcCases) {
                pcCases.push({
                    "fullName": data.pcCases[pcCase].fullName,
                    "price": data.pcCases[pcCase].price
                })
            }
            return pcCases
        }
        function getRams() {
            var rams = []
            for (ram in data.rams) {
                rams.push({
                    "fullName": data.rams[ram].fullName,
                    "price": data.rams[ram].price
                })
            }
            return rams
        }
    </script>
    <script id="Data Arrays - Solutions">
        function performancePartsForBuild(cpu, gpu, gpuCount, priceCpuGpus, price, ramChannel, ramSpeed, score) {
            var parts = {
                "cpu": cpu,
                "gpu": gpu,
                "gpuCount": gpuCount,
                "priceCpuGpus": priceCpuGpus,
                "price": price,
                "ramChannel": ramChannel,
                "ramSpeed": ramSpeed,
                "score": score,
                "stopPicking": false
            }
            return parts
        }
        function partsForBuild(pcCase, cpu, ramChannel, ramSpeed, ram, gpuCount, gpuType, gpu, mobo, budgetTotal, budgetReserved, price, priceAllParts, score) {
            var build = {
                "pcCase": pcCase,
                "cpu": cpu,
                "ramChannel": ramChannel,
                "ramSpeed": ramSpeed,
                "ram": ram,
                "gpuCount": gpuCount,
                "gpuType": gpuType,
                "gpu": gpu,
                "mobo": mobo,
                "budgetTotal": budgetTotal,
                "budgetReserved": budgetReserved,
                "price": price,
                "priceAllParts": priceAllParts,
                "score": score,
                "selected": false
            }
            return build
        }
        function partsForReplacer(cpu, gpu1Type, gpu1, gpu2Type, gpu2, mobo, budgetTotal, budgetReserved, price) {
            var parts = {
                "cpu": cpu,
                "gpu1Type": gpu1Type,
                "gpu1": gpu1,
                "gpu2Type": gpu2Type,
                "gpu2": gpu2,
                "mobo": mobo,
                "budgetTotal": budgetTotal,
                "budgetReserved": budgetReserved,
                "price": price,
                "selected": false
            }
            return parts
        }
    </script>

    <script id="Input Manipulation">
        function numberOrDefault(inputString, defaultValue) {
            var result = null
            if ((inputString != "") && (!isNaN(Number(inputString)))) {
                result = Number(inputString)
            }
            else {
                result = defaultValue
            }
            return result
        }
    </script>

    <script id="Blurring">
        function blurBackground(id) {
            id.style.filter = "blur(8px)"
        }
        function unblurBackground(id) {
            id.style.filter = "blur(0px)"
        }
    </script>

    <script id="Navigation Bar">
        function showPage(id) {
            document.getElementById('div3DMarkScoreCalculator').style.display = ((id == 'div3DMarkScoreCalculator') ? "block" : "none")
            document.getElementById('divBuildMaker').style.display = ((id == 'divBuildMaker') ? "block" : "none")
            document.getElementById('divBuildUpgrader').style.display = ((id == 'divBuildUpgrader') ? "block" : "none")
            document.getElementById('divPartReplacer').style.display = ((id == 'divPartReplacer') ? "block" : "none")
            document.getElementById('divHistoryAndSaves').style.display = ((id == 'divHistoryAndSaves') ? "block" : "none")
        }
    </script>
    <script id="3D Mark Score Calculator">
        function CalculatorCalculate() {
            var showAlerts = true

            var form = document.getElementById('form3DMarkScoreCalculator')

            var selectedCpu = form.input3DMarkCpu.value
            var selectedRamSpeed = form.select3DMarkRamSpeed.value
            var selectedRamChannel = form.select3DMarkRamChannel.value
            var selectedGpu = form.input3DMarkGpu.value
            var selectedGpuCount = form.select3DMarkGpuCount.value

            var data = data3DMark

            var alertMessage = ""
            if (!data.cpus[selectedCpu]) {
                alertMessage = "CPU not found."
            } else if (selectedRamChannel > data.cpus[selectedCpu].maxMemoryChannels) {
                alertMessage = "CPU only supports " + data.cpus[selectedCpu].maxMemoryChannels + " RAM Channels."
            } else if (!data.gpus[selectedGpu]) {
                alertMessage = "GPU not found."
            } else if (!cpuSupportsGpu(selectedCpu, selectedGpu)) {
                alertMessage = "CPU does not support GPU."
            } else if (selectedGpuCount == "2" && data.gpus[selectedGpu].multiGPU == null) {
                alertMessage = "Selected GPU does not support multi-GPU."
            }
            if (alertMessage != "") {
                if (showAlerts) {
                    alert(alertMessage)
                }
                return false
            }

            var calculatorCpuScore = getCpuScore(data, selectedCpu, selectedRamChannel, selectedRamSpeed)
            var calculatorGpuScore = getGpuScore(data, selectedGpu, selectedGpuCount)
            var calculatorSystemScore = getSystemScore(calculatorCpuScore, calculatorGpuScore)
            var calculatorGpuType = data.gpus[selectedGpu].gpuType
            var calculatorSystemWatts = getSystemWatts(data, selectedCpu, selectedGpu, selectedGpuCount)
            var calculatorCpuPriceNew = data.cpus[selectedCpu].price
            var calculatorCpuPriceUsed = data.cpus[selectedCpu].sellPrice
            var calculatorGpusPriceNew = selectedGpuCount * data.gpus[selectedGpu].price
            var calculatorGpusPriceUsed = selectedGpuCount * data.gpus[selectedGpu].sellPrice

            document.getElementById('td3DMarkCpuScore').innerText = calculatorCpuScore
            document.getElementById('td3DMarkGpuScore').innerText = calculatorGpuScore
            document.getElementById('td3DMarkSystemScore').innerText = calculatorSystemScore
            document.getElementById('td3DMarkGpuType').innerText = calculatorGpuType
            document.getElementById('td3DMarkSystemWatts').innerText = calculatorSystemWatts
            document.getElementById('td3DMarkCpuPriceNew').innerText = calculatorCpuPriceNew
            document.getElementById('td3DMarkCpuPriceUsed').innerText = calculatorCpuPriceUsed
            document.getElementById('td3DMarkGpusPriceNew').innerText = calculatorGpusPriceNew
            document.getElementById('td3DMarkGpusPriceUsed').innerText = calculatorGpusPriceUsed

            // Save Build to History
            var form = document.getElementById('form3DMarkScoreCalculator')
            saveBuild(
                '-',
                form.input3DMarkCpu.value,
                form.select3DMarkRamChannel.value,
                form.select3DMarkRamSpeed.value,
                '-',
                form.select3DMarkGpuCount.value,
                calculatorGpuType,
                form.input3DMarkGpu.value,
                '-',
                calculatorCpuPriceNew + calculatorGpusPriceNew,
                '-',
                calculatorSystemScore,
                calculatorSystemWatts,
                'div3DMarkScoreCalculatorForm',
                '-'
            )
        }
    </script>
    <script id="Build Maker">
        function BuildMakerGetBuilds() {
            var showAlerts = true

            var form = document.getElementById('formBuildMaker')
            var table = document.getElementById('tableBuildMakerResults')
            var tableCells = 14
            resetResultsTable(table, 0, tableCells)

            var budgetTotal = Number(form.inputBuildMakerBudget.value)
            var budgetReserved = numberOrDefault(form.inputBuildMakerReservedBudget.value, 400)
            var budgetForParts = budgetTotal - budgetReserved

            var target3DMarkScore = Number(form.inputBuildMakerTarget3DMarkScore.value)
            var target3DMarkScoreOffset = numberOrDefault(form.inputBuildMakerTarget3DMarkScoreOffset.value, 400)
            var target3DMarkScoreMaximum = target3DMarkScore + target3DMarkScoreOffset

            var resultsRequested = numberOrDefault(form.inputBuildMakerResultsRequested.value, 15)

            var selectedCpuSocket = form.selectBuildMakerCpuSocket.value
            var selectedGpuCount = form.selectBuildMakerGpuCount.value
            var selectedGpuType = form.selectBuildMakerGpuType.value
            var includeMotherboard = form.inputBuildMakerIncludeMotherboard.checked
            var includeRamPart = form.inputBuildMakerIncludeRamPart.checked
            var includeCase = form.inputBuildMakerIncludeCase.checked
            var needCpuOverclock = form.inputBuildMakerNeedCpuOverclock.checked

            var alertMessage = ""
            if (!isLevelSet()) {
                alertMessage = "Select \"All Parts Unlocked\", or set a Level and % Through."
            } else if (isNaN(budgetTotal) || budgetTotal == 0) {
                alertMessage = "Budget is required."
            } else if (isNaN(target3DMarkScore) || target3DMarkScore == 0) {
                alertMessage = "Score is required."
            }
            if (alertMessage != "") {
                if (showAlerts) {
                    alert(alertMessage)
                }
                return false
            }

            var score

            var mobosByPrice = getMobos().sort(sortByPrice)
            var mobosByPriceDesc = getMobos().sort(sortByPriceDesc)
            var casesByPrice = getCases().sort(sortByPrice)
            var casesByPriceDesc = getCases().sort(sortByPriceDesc)
            var ramsByPrice = getRams().sort(sortByPrice)
            var ramsByPriceDesc = getRams().sort(sortByPriceDesc)

            // Build array of parts that would work for performance
            var performanceParts = []

            // Cpu
            for (cpu in data.cpus) {
                cpuPrice = data.cpus[cpu].price
                if ((cpuPrice >= budgetForParts) ||
                    (needCpuOverclock && !(data.cpus[cpu].canOverclock == "Yes")) ||
                    (selectedCpuSocket != "Any" && selectedCpuSocket != data.cpus[cpu].cpuSocket)) {
                    continue
                }

                // Gpu
                for (gpu in data.gpus) {
                    if ((selectedGpuType != "Any" && selectedGpuType != data.gpus[gpu].gpuType) ||
                        (!cpuSupportsGpu(cpu, gpu))) {
                        continue
                    }
                    for (gpuCount = 1; gpuCount <= 2; gpuCount++) {
                        gpusPrice = gpuCount * data.gpus[gpu].price
                        if ((cpuPrice + gpusPrice > budgetForParts) ||
                            (selectedGpuCount != "Any" && selectedGpuCount != gpuCount) ||
                            (gpuCount == 2 && data.gpus[gpu].multiGPU == null)) {
                            continue
                        }

                        // Ram Channel
                        for (ramChannel = 1; ramChannel <= data.cpus[cpu].maxMemoryChannels; ramChannel++) {
                            var foundRamCombinationWithinScoreMaximum = false

                            // Ram Speed
                            for (ramSpeed in data.ramSpeeds[getCpuSocketForRamSpeeds(data.cpus[cpu].cpuSocket)]) {
                                score =
                                    getSystemScore(
                                        getCpuScore(data, cpu, ramChannel, ramSpeed),
                                        getGpuScore(data, gpu, gpuCount)
                                    )
                                if (score > target3DMarkScoreMaximum) {
                                    // Score too high, and can skip the rest
                                    break
                                }
                                else {
                                    foundRamCombinationWithinScoreMaximum = true
                                }
                                if (score >= target3DMarkScore) {

                                    priceCpuGpus = data.cpus[cpu].price + (gpuCount * data.gpus[gpu].price)
                                    priceRequestedParts = priceCpuGpus
                                    priceAllParts = priceRequestedParts

                                    // Find cheapest combination of other parts

                                    // Find cheapest mobo
                                    cheapestMoboFound = false
                                    for (moboOption in mobosByPrice) {
                                        mobo = mobosByPrice[moboOption].fullName

                                        if ((!moboSupportsCpu(mobo, cpu)) ||
                                            (!moboSupportsGpu(mobo, gpu, gpuCount)) ||
                                            (!moboSupportsRamCount(mobo, ramChannel)) ||
                                            (needCpuOverclock && !(data.mobos[mobo].canOverclock == "Yes")) ||
                                            (!data.mobos[mobo].memorySpeedSteps.includes(ramSpeed.toString()))) {
                                            continue
                                        }

                                        // Found the cheapest
                                        cheapestMoboFound = true
                                        priceRequestedParts += (includeMotherboard ? data.mobos[mobo].price : 0)
                                        priceAllParts += data.mobos[mobo].price
                                        break
                                    }
                                    if ((!cheapestMoboFound) ||
                                        (priceRequestedParts > budgetForParts) ||
                                        (priceAllParts > budgetTotal)) {
                                        // cheapest would not work
                                        continue
                                    }

                                    // Find cheapest Case
                                    cheapestCaseFound = false
                                    for (pcCaseOption in casesByPrice) {
                                        pcCase = casesByPrice[pcCaseOption].fullName

                                        if ((!caseSupportsMobo(pcCase, mobo)) ||
                                            (!caseSupportsGpu(pcCase, gpu, gpuCount))) {
                                            continue
                                        }

                                        // Found the cheapest
                                        cheapestCaseFound = true
                                        priceRequestedParts += (includeCase ? data.pcCases[pcCase].price : 0)
                                        priceAllParts += data.pcCases[pcCase].price
                                        break
                                    }
                                    if ((!cheapestCaseFound) ||
                                        (priceRequestedParts > budgetForParts) ||
                                        (priceAllParts > budgetTotal)) {
                                        // cheapest would not work
                                        continue
                                    }

                                    // Find cheapest Ram
                                    cheapestRamFound = false
                                    for (ramOption in ramsByPrice) {
                                        ram = ramsByPrice[ramOption].fullName

                                        if ((data.rams[ram].frequency != ramSpeed) ||
                                            (!moboSupportsRamType(mobo, ram))) {
                                            continue
                                        }

                                        // Found the cheapest
                                        cheapestRamFound = true
                                        priceRequestedParts += (includeRamPart ? (ramChannel * data.rams[ram].price) : 0)
                                        priceAllParts += (ramChannel * data.rams[ram].price)
                                        break
                                    }
                                    if ((!cheapestRamFound) ||
                                        (priceRequestedParts > budgetForParts) ||
                                        (priceAllParts > budgetTotal)) {
                                        // cheapest would not work
                                        continue
                                    }

                                    // Found the cheapest, for this combination
                                    performanceParts.push(
                                        performancePartsForBuild(
                                            cpu, gpu, gpuCount,
                                            priceCpuGpus,
                                            priceAllParts,
                                            ramChannel, ramSpeed, score
                                        )
                                    )
                                }
                            }
                            // No need to check the other Ram Channels
                            if (!foundRamCombinationWithinScoreMaximum) {
                                break
                            }
                        }
                    }
                }
            }

            var results = []

            // Get results for 3 modes:
            // Mode 0: Cheapest result
            // Mode 1: Most expensive result
            // Mode 2: The rest of the results at random
            for (resultMode = 0; resultMode <= 2; resultMode++) {

                // Set results requested for mode
                resultsNeededToEndMode = resultMode == 0 ? 1 : resultMode == 1 ? 2 : resultMode == 2 ? resultsRequested : 0

                // Set performance parts
                performanceParts.sort(resultMode == 0 ? sortByPrice : resultMode == 1 ? sortByPriceDesc : resultMode == 2 ? sortByRandom : null)
                // Reset performance parts
                for (performancePartsIndex = 0; performancePartsIndex < performanceParts.length; performancePartsIndex++) {
                    performancePartsCombo = performanceParts[performancePartsIndex]
                    performancePartsCombo.stopPicking = false
                }

                performancePartsSearched = 0
                while ((performancePartsSearched < performanceParts.length) &&
                    (results.length < resultsNeededToEndMode)) {

                    // Pick performance part combination at random
                    for (performancePartsIndex = 0; performancePartsIndex < performanceParts.length; performancePartsIndex++) {
                        if (results.length >= resultsNeededToEndMode) {
                            break
                        }
                        performancePartsCombo = performanceParts[performancePartsIndex]
                        if (performancePartsCombo.stopPicking) {
                            continue
                        }

                        cpu = performancePartsCombo.cpu
                        gpu = performancePartsCombo.gpu
                        gpuCount = performancePartsCombo.gpuCount
                        priceCpuGpus = performancePartsCombo.priceCpuGpus
                        ramChannel = performancePartsCombo.ramChannel
                        ramSpeed = performancePartsCombo.ramSpeed
                        score = performancePartsCombo.score

                        // Pick additional part combinations that would work
                        matchFound = false

                        // Get mobo
                        mobos = resultMode == 0 ? mobosByPrice : resultMode == 1 ? mobosByPriceDesc : resultMode == 2 ? getMobos().sort(sortByRandom) : null
                        for (moboIndex = 0; moboIndex < mobos.length; moboIndex++) {
                            mobo = mobos[moboIndex].fullName
                            moboPrice = mobos[moboIndex].price

                            if ((priceCpuGpus + (includeMotherboard ? moboPrice : 0) > budgetForParts) ||
                                (priceCpuGpus + moboPrice > budgetTotal) ||
                                (needCpuOverclock && !(data.mobos[mobo].canOverclock == "Yes")) ||
                                (!moboSupportsCpu(mobo, cpu)) ||
                                (!moboSupportsGpu(mobo, gpu, gpuCount)) ||
                                (!moboSupportsRamCount(mobo, ramChannel)) ||
                                (!data.mobos[mobo].memorySpeedSteps.includes(ramSpeed.toString()))) {
                                continue
                            }

                            // Get case
                            pcCases = resultMode == 0 ? casesByPrice : resultMode == 1 ? casesByPriceDesc : resultMode == 2 ? getCases().sort(sortByRandom) : null
                            for (pcCaseIndex = 0; pcCaseIndex < pcCases.length; pcCaseIndex++) {
                                pcCase = pcCases[pcCaseIndex].fullName
                                pcCasePrice = pcCases[pcCaseIndex].price

                                if ((priceCpuGpus + (includeMotherboard ? moboPrice : 0) + (includeCase ? pcCasePrice : 0) > budgetForParts) ||
                                    (priceCpuGpus + moboPrice + pcCasePrice > budgetTotal) ||
                                    (!caseSupportsMobo(pcCase, mobo)) ||
                                    (!caseSupportsGpu(pcCase, gpu, gpuCount))) {
                                    continue
                                }

                                // Ram
                                rams = resultMode == 0 ? ramsByPrice : resultMode == 1 ? ramsByPriceDesc : resultMode == 2 ? getRams().sort(sortByRandom) : null
                                for (ramIndex = 0; ramIndex < rams.length; ramIndex++) {
                                    ram = rams[ramIndex].fullName
                                    ramPrice = rams[ramIndex].price

                                    if ((priceCpuGpus + (includeMotherboard ? moboPrice : 0) + (includeCase ? pcCasePrice : 0) + (includeRamPart ? (ramChannel * ramPrice) : 0) > budgetForParts) ||
                                        (priceCpuGpus + moboPrice + pcCasePrice + (ramChannel * ramPrice) > budgetTotal) ||
                                        (data.rams[ram].frequency != ramSpeed) ||
                                        (!moboSupportsRamType(mobo, ram))) {
                                        continue
                                    }

                                    // Found a combination that works!

                                    if (!includeMotherboard) {
                                        mobo = ""
                                        moboPrice = 0
                                    }
                                    if (!includeCase) {
                                        pcCase = ""
                                        pcCasePrice = 0
                                    }
                                    if (!includeRamPart) {
                                        ram = ""
                                        ramPrice = 0
                                    }

                                    // See if it was already included as a result
                                    if (results.find(
                                        el =>
                                            el.cpu == cpu &&
                                            el.gpu == gpu &&
                                            el.gpuCount == gpuCount &&
                                            el.ramChannel == ramChannel &&
                                            el.ramSpeed == ramSpeed &&
                                            el.mobo == mobo &&
                                            el.pcCase == pcCase &&
                                            el.ram == ram
                                    ) == null) {

                                        // Store the match!
                                        results.push(
                                            partsForBuild(
                                                pcCase, cpu, ramChannel, ramSpeed, ram, gpuCount, data.gpus[gpu].gpuType, gpu, mobo, budgetTotal, budgetReserved,
                                                priceCpuGpus + moboPrice + pcCasePrice + (ramChannel * ramPrice),
                                                priceCpuGpus + moboPrice + pcCasePrice + (ramChannel * ramPrice),
                                                score))

                                        // Set match variable and break, to get a new Performance Part combination to start from
                                        matchFound = true
                                        break
                                    }
                                }
                                if (matchFound) {
                                    break
                                }
                            }
                            if (matchFound) {
                                break
                            }
                        }
                        if (!matchFound) {
                            performancePartsCombo.stopPicking = true
                            performancePartsSearched += 1
                        }
                    }
                }
            }

            results.sort(sortByPrice)

            resetResultsTable(table, results.length, tableCells)

            for (i = 1; i < results.length + 1; i++) {
                table.rows[i].cells[0].className = "tdCase"
                table.rows[i].cells[0].innerHTML = results[i - 1].pcCase

                table.rows[i].cells[1].className = "tdCpu"
                table.rows[i].cells[1].innerHTML = results[i - 1].cpu

                table.rows[i].cells[2].className = "tdramChannel"
                table.rows[i].cells[2].innerHTML = results[i - 1].ramChannel
                table.rows[i].cells[3].className = "tdRamSpeed"
                table.rows[i].cells[3].innerHTML = results[i - 1].ramSpeed
                table.rows[i].cells[4].className = "tdRamPart"
                table.rows[i].cells[4].innerHTML = results[i - 1].ram

                table.rows[i].cells[5].className = "tdGpuCount"
                table.rows[i].cells[5].innerHTML = results[i - 1].gpuCount
                table.rows[i].cells[6].className = "tdGpuType"
                table.rows[i].cells[6].innerHTML = results[i - 1].gpuType
                table.rows[i].cells[7].className = "tdGpuPart"
                table.rows[i].cells[7].innerHTML = results[i - 1].gpu

                table.rows[i].cells[8].className = "tdMobo"
                table.rows[i].cells[8].innerHTML = results[i - 1].mobo

                table.rows[i].cells[9].className = "tdPrice"
                table.rows[i].cells[9].innerHTML = results[i - 1].price
                table.rows[i].cells[10].className = "tdPrice"
                table.rows[i].cells[10].innerHTML = results[i - 1].budgetTotal - results[i - 1].price

                table.rows[i].cells[11].className = "tdScore"
                table.rows[i].cells[11].innerHTML = results[i - 1].score

                table.rows[i].cells[12].className = "tdOther"
                table.rows[i].cells[12].innerHTML = getSystemWatts(data, results[i - 1].cpu, results[i - 1].gpu, results[i - 1].gpuCount)

                table.rows[i].cells[13].className = "tdOther"
                table.rows[i].cells[13] = addSaveButton(table.rows[i].cells[13], i)
            }

            if (showAlerts && results.length == 0) {
                alert("No builds found.")
            }
        }

        var temp
        function addSaveButton(target, id) {
            var button = document.createElement('BUTTON')
            button.id = id
            button.className = "buttonSave"
            button.onclick = function () {
                blurBackground(document.getElementById('divBuildMakerForm'))
                blurBackground(document.getElementById('divBuildMakerResults'))
                showSaver(document.getElementById('divBuildMakerSaveForm'))
                temp = this.id
            }
            var text = document.createTextNode('Save')
            button.append(text)
            target.append(button)
        }
        function showSaver(id) {
            id.style.display = "block"
        }
        function hideSaver(id) {
            id.style.display = "none"
        }

        function ProcessBuildMakerSave(saveBuild) {
            unblurBackground(document.getElementById('divBuildMakerForm'))
            unblurBackground(document.getElementById('divBuildMakerResults'))
            hideSaver(document.getElementById('divBuildMakerSaveForm'))
            if (saveBuild) {
                savePcBuild(
                    document.getElementById('tableBuildMakerResults').rows[temp],
                    'build',
                    document.getElementById('formBuildMakerSave').inputBuildMakerSaveFormComment.value
                )
            }
        }
    </script>
    <script id="Build Upgrader">
        function BuildUpgraderGetUpgrades() {
            var showAlerts = true

            var form = document.getElementById('formBuildUpgrader')
            var table = document.getElementById('tableBuildUpgraderResults')
            var tableCells = 9
            resetResultsTable(table, 0, tableCells)

            var budgetTotal = Number(form.inputBuildUpgraderBudget.value)
            var budgetReserved = numberOrDefault(form.inputBuildUpgraderReservedBudget.value, 0)
            var budgetForParts = budgetTotal - budgetReserved

            var target3DMarkScore = Number(form.inputBuildUpgraderTarget3DMarkScore.value)
            var target3DMarkScoreOffset = numberOrDefault(form.inputBuildUpgraderTarget3DMarkScoreOffset.value, 400)
            var target3DMarkScoreMaximum = target3DMarkScore + target3DMarkScoreOffset

            var resultsRequested = numberOrDefault(form.inputBuildUpgraderResultsRequested.value, 200)

            var originalSystemCase = form.inputBuildUpgraderOriginalSystemCase.value
            var originalSystemM2 = form.inputBuildUpgraderOriginalSystemM2.value
            var originalSystemCpu = form.inputBuildUpgraderOriginalSystemCpu.value
            var originalSystemRamSpeed = form.selectBuildUpgraderOriginalSystemRamSpeed.value
            var originalSystemRamSticks = numberOrDefault(form.inputBuildUpgraderRamSticks.value, 1)
            var originalSystemGpu = form.inputBuildUpgraderOriginalSystemGpu.value
            var originalSystemGpuCount = form.selectBuildUpgraderOriginalSystemGpuCount.value
            var originalSystemMobo = form.selectBuildUpgraderOriginalSystemMobo.value

            var selectedGpuCount = form.selectBuildUpgraderOptionsGpuCount.value
            var selectedGpuType = form.selectBuildUpgraderOptionsGpuType.value

            var alertMessage = ""
            if (!isLevelSet()) {
                alertMessage = "Select \"All Parts Unlocked\", or set a Level and % Through."
            } else if (isNaN(budgetTotal) || budgetTotal == 0) {
                alertMessage = "Budget is required."
            } else if (isNaN(target3DMarkScore) || target3DMarkScore == 0) {
                alertMessage = "Score is required."
            } else if (!data.cpus[originalSystemCpu]) {
                alertMessage = "CPU not found."
            } else if (originalSystemRamSticks < 1) {
                alertMessage = "RAM Sticks is required."
            } else if (!data.gpus[originalSystemGpu]) {
                alertMessage = "GPU not found."
            } else if (!cpuSupportsGpu(originalSystemCpu, originalSystemGpu)) {
                alertMessage = "CPU does not support GPU."
            } else if (originalSystemGpuCount == "2" && data.gpus[originalSystemGpu].multiGPU == null) {
                alertMessage = "Selected GPU does not support multi-GPU."
            } else if (!moboSupportsCpu(originalSystemMobo, originalSystemCpu)) {
                alertMessage = "Selected CPU and Motherboard are incompatible."
            } else if (!moboSupportsGpu(originalSystemMobo, originalSystemGpu, originalSystemGpuCount)) {
                alertMessage = "Motherboard does not support this Multi-GPU type."
            } else if (!moboSupportsRamCount(originalSystemMobo, originalSystemRamSticks)) {
                alertMessage = "Motherboard does not support this many RAM Sticks."
            } else if (originalSystemCase != "" && !data.pcCases[originalSystemCase]) {
                alertMessage = "Case not found."
            } else if (originalSystemCase != "" && !caseSupportsMobo(originalSystemCase, originalSystemMobo)) {
                alertMessage = "Case does not support motherboard."
            } else if (originalSystemCase != "" && originalSystemGpu != "" && !caseSupportsGpu(originalSystemCase, originalSystemGpu, originalSystemGpuCount)) {
                alertMessage = "Case does not support GPU(s)."
            } else if (originalSystemM2 != "" && !data.storages[originalSystemM2]) {
                alertMessage = "M.2 not found."
            } else if (originalSystemM2 != "" && !moboSupportsM2(originalSystemMobo, originalSystemM2)) {
                alertMessage = "Motherboard does not support this M.2."
            }
            if (alertMessage != "") {
                if (showAlerts) {
                    alert(alertMessage)
                }
                return false
            }

            var originalSystemRamChannel = Math.min(originalSystemRamSticks, data.cpus[originalSystemCpu].maxMemoryChannels)
            var originalSystemRamSpeedForCalc = getRamSpeedXMP(originalSystemRamSpeed, originalSystemMobo)
            var originalSystemScore = getSystemScore(getCpuScore(data, originalSystemCpu, originalSystemRamChannel, originalSystemRamSpeedForCalc), getGpuScore(data, originalSystemGpu, originalSystemGpuCount))
            if (originalSystemScore >= target3DMarkScore) {
                if (showAlerts) {
                    alert("No upgrade is needed. However, the calculator will still list results for part replacements.")
                }
            }

            var pcCase = originalSystemCase
            var cpu
            var mobo
            var gpu
            var gpuCount
            var m2 = originalSystemM2

            var ramSpeed
            var ramChannel

            var results = []
            var score
            var price

            /* CPU upgrade */
            mobo = originalSystemMobo
            gpu = originalSystemGpu
            gpuCount = originalSystemGpuCount
            ramSpeed = getRamSpeedXMP(originalSystemRamSpeed, mobo)
            for (cpu in data.cpus) {
                if ((!moboSupportsCpu(mobo, cpu)) ||
                    (!cpuSupportsGpu(cpu, gpu))) {
                    continue
                }

                price = data.cpus[cpu].price
                if (price > budgetForParts) {
                    continue
                }

                ramChannel = Math.min(originalSystemRamSticks, data.cpus[cpu].maxMemoryChannels)

                score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                    results.push(partsForBuild("", cpu, "", "", "", "", "", "", "", budgetTotal, budgetReserved, price, price, score))
                }
            }

            /* GPU upgrade */
            mobo = originalSystemMobo
            cpu = originalSystemCpu
            ramSpeed = getRamSpeedXMP(originalSystemRamSpeed, mobo)
            ramChannel = Math.min(originalSystemRamSticks, data.cpus[cpu].maxMemoryChannels)
            for (gpu in data.gpus) {
                if ((selectedGpuType != "Any" && selectedGpuType != data.gpus[gpu].gpuType) ||
                    (!cpuSupportsGpu(cpu, gpu))) {
                    continue
                }
                for (gpuCount = 1; gpuCount <= 2; gpuCount++) {
                    if ((selectedGpuCount != "Any" && selectedGpuCount != gpuCount) ||
                        (!moboSupportsGpu(mobo, gpu, gpuCount)) ||
                        (pcCase != "" && !caseSupportsGpu(pcCase, gpu, gpuCount))) {
                        continue
                    }

                    price = (gpuCount * data.gpus[gpu].price)
                    if (price <= budgetForParts) {
                        score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                        if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                            results.push(partsForBuild("", "", "", "", "", gpuCount, data.gpus[gpu].gpuType, gpu, "", budgetTotal, budgetReserved, price, price, score))
                        }
                    }
                    if (originalSystemGpuCount == 1 && gpuCount == "2" && data.gpus[originalSystemGpu].fullName == data.gpus[gpu].fullName) {
                        price = data.gpus[gpu].price
                        if (price <= budgetForParts) {
                            score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                            if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                results.push(partsForBuild("", "", "", "", "", "1 + 1", data.gpus[gpu].gpuType, gpu, "", budgetTotal, budgetReserved, price, price, score))
                            }
                        }
                    }
                }
            }

            /* CPU+GPU upgrade */
            mobo = originalSystemMobo
            ramSpeed = getRamSpeedXMP(originalSystemRamSpeed, mobo)
            for (cpu in data.cpus) {
                if (!moboSupportsCpu(mobo, cpu)) {
                    continue
                }

                ramChannel = Math.min(originalSystemRamSticks, data.cpus[cpu].maxMemoryChannels)

                for (gpu in data.gpus) {
                    if ((selectedGpuType != "Any" && selectedGpuType != data.gpus[gpu].gpuType) ||
                        (!cpuSupportsGpu(cpu, gpu))) {
                        continue
                    }
                    for (gpuCount = 1; gpuCount <= 2; gpuCount++) {
                        if ((selectedGpuCount != "Any" && selectedGpuCount != gpuCount) ||
                            (!moboSupportsGpu(mobo, gpu, gpuCount)) ||
                            (pcCase != "" && !caseSupportsGpu(pcCase, gpu, gpuCount))) {
                            continue
                        }

                        price = data.cpus[cpu].price + (gpuCount * data.gpus[gpu].price)
                        if (price <= budgetForParts) {
                            score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                            if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                results.push(partsForBuild("", cpu, "", "", "", gpuCount, data.gpus[gpu].gpuType, gpu, "", budgetTotal, budgetReserved, price, price, score))
                            }
                        }
                        if (originalSystemGpuCount == 1 && gpuCount == "2" && data.gpus[originalSystemGpu].fullName == data.gpus[gpu].fullName) {
                            price = data.cpus[cpu].price + data.gpus[gpu].price
                            if (price <= budgetForParts) {
                                score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                                if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                    results.push(partsForBuild("", cpu, "", "", "", "1 + 1", data.gpus[gpu].gpuType, gpu, "", budgetTotal, budgetReserved, price, price, score))
                                }
                            }
                        }
                    }
                }
            }

            /* CPU upgrade, motherboard change */
            gpu = originalSystemGpu
            gpuCount = originalSystemGpuCount
            for (mobo in data.mobos) {
                if ((pcCase != "" && !caseSupportsMobo(pcCase, mobo)) ||
                    (m2 != "" && !moboSupportsM2(mobo, m2)) ||
                    (!moboSupportsGpu(mobo, gpu, gpuCount))) {
                    continue
                }

                ramSpeed = getRamSpeedXMP(originalSystemRamSpeed, mobo)

                for (cpu in data.cpus) {
                    if ((!moboSupportsCpu(mobo, cpu)) ||
                        (!cpuSupportsGpu(cpu, gpu))) {
                        continue
                    }

                    price = data.mobos[mobo].price + data.cpus[cpu].price
                    if (price > budgetForParts) {
                        continue
                    }

                    ramChannel = Math.min(originalSystemRamSticks, data.cpus[cpu].maxMemoryChannels)

                    score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                    if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                        results.push(partsForBuild("", cpu, "", "", "", "", "", "", mobo, budgetTotal, budgetReserved, price, price, score))
                    }
                }
            }

            /* GPU upgrade, motherboard change */
            cpu = originalSystemCpu
            ramChannel = Math.min(originalSystemRamSticks, data.cpus[cpu].maxMemoryChannels)
            for (mobo in data.mobos) {
                if ((pcCase != "" && !caseSupportsMobo(pcCase, mobo)) ||
                    (m2 != "" && !moboSupportsM2(mobo, m2)) ||
                    (!moboSupportsCpu(mobo, cpu))) {
                    continue
                }

                ramSpeed = getRamSpeedXMP(originalSystemRamSpeed, mobo)

                for (gpu in data.gpus) {
                    if ((selectedGpuType != "Any" && selectedGpuType != data.gpus[gpu].gpuType) ||
                        (!cpuSupportsGpu(cpu, gpu))) {
                        continue
                    }
                    for (gpuCount = 1; gpuCount <= 2; gpuCount++) {
                        if ((selectedGpuCount != "Any" && selectedGpuCount != gpuCount) ||
                            (!moboSupportsGpu(mobo, gpu, gpuCount)) ||
                            (pcCase != "" && !caseSupportsGpu(pcCase, gpu, gpuCount))) {
                            continue
                        }

                        price = data.mobos[mobo].price + (gpuCount * data.gpus[gpu].price)
                        if (price <= budgetForParts) {
                            score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                            if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                results.push(partsForBuild("", "", "", "", "", gpuCount, data.gpus[gpu].gpuType, gpu, mobo, budgetTotal, budgetReserved, price, price, score))
                            }
                        }
                        if (originalSystemGpuCount == 1 && gpuCount == "2" && data.gpus[originalSystemGpu].fullName == data.gpus[gpu].fullName) {
                            price = data.mobos[mobo].price + data.gpus[gpu].price
                            if (price <= budgetForParts) {
                                score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                                if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                    results.push(partsForBuild("", "", "", "", "", "1 + 1", data.gpus[gpu].gpuType, gpu, mobo, budgetTotal, budgetReserved, price, price, score))
                                }
                            }
                        }
                    }
                }
            }

            /* CPU+GPU upgrade, motherboard change */
            for (mobo in data.mobos) {
                if ((pcCase != "" && !caseSupportsMobo(pcCase, mobo)) ||
                    (m2 != "" && !moboSupportsM2(mobo, m2))) {
                    continue
                }

                ramSpeed = getRamSpeedXMP(originalSystemRamSpeed, mobo)

                for (cpu in data.cpus) {
                    if (!moboSupportsCpu(mobo, cpu)) {
                        continue
                    }

                    ramChannel = Math.min(originalSystemRamSticks, data.cpus[cpu].maxMemoryChannels)

                    for (gpu in data.gpus) {
                        if ((selectedGpuType != "Any" && selectedGpuType != data.gpus[gpu].gpuType) ||
                            (!cpuSupportsGpu(cpu, gpu))) {
                            continue
                        }
                        for (gpuCount = 1; gpuCount <= 2; gpuCount++) {
                            if ((selectedGpuCount != "Any" && selectedGpuCount != gpuCount) ||
                                (!moboSupportsGpu(mobo, gpu, gpuCount)) ||
                                (pcCase != "" && !caseSupportsGpu(pcCase, gpu, gpuCount))) {
                                continue
                            }

                            price = data.mobos[mobo].price + data.cpus[cpu].price + (gpuCount * data.gpus[gpu].price)
                            if (price <= budgetForParts) {
                                score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                                if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                    results.push(partsForBuild("", cpu, "", "", "", gpuCount, data.gpus[gpu].gpuType, gpu, mobo, budgetTotal, budgetReserved, price, price, score))
                                }
                            }
                            if (originalSystemGpuCount == 1 && gpuCount == "2" && data.gpus[originalSystemGpu].fullName == data.gpus[gpu].fullName) {
                                price = data.mobos[mobo].price + data.cpus[cpu].price + data.gpus[gpu].price
                                if (price <= budgetForParts) {
                                    score = getSystemScore(getCpuScore(data, cpu, ramChannel, ramSpeed), getGpuScore(data, gpu, gpuCount))
                                    if ((score >= target3DMarkScore) && (score < target3DMarkScoreMaximum)) {
                                        results.push(partsForBuild("", cpu, "", "", "", "1 + 1", data.gpus[gpu].gpuType, gpu, mobo, budgetTotal, budgetReserved, price, price, score))
                                    }
                                }
                            }
                        }
                    }
                }
            }

            results.sort(sortByPrice)
            results = limitResultsToFirstLastAndRandomMiddle(results, resultsRequested)
            results.sort(sortByPrice)

            resetResultsTable(table, results.length, tableCells)

            for (i = 1; i < results.length + 1; i++) {
                table.rows[i].cells[0].className = "tdCpu"
                table.rows[i].cells[0].innerHTML = results[i - 1].cpu

                //table.rows[i].cells[?].className = "tdramChannel"
                //table.rows[i].cells[?].innerHTML = results[i - 1].ramChannel
                //table.rows[i].cells[?].className = "tdRamSpeed"
                //table.rows[i].cells[?].innerHTML = results[i - 1].ramSpeed
                //table.rows[i].cells[?].className = "tdRamPart"
                //table.rows[i].cells[?].innerHTML = results[i - 1].ram

                table.rows[i].cells[1].className = "tdGpuCount"
                table.rows[i].cells[1].innerHTML = results[i - 1].gpuCount
                table.rows[i].cells[2].className = "tdGpuType"
                table.rows[i].cells[2].innerHTML = results[i - 1].gpuType
                table.rows[i].cells[3].className = "tdGpuPart"
                table.rows[i].cells[3].innerHTML = results[i - 1].gpu

                table.rows[i].cells[4].className = "tdMobo"
                table.rows[i].cells[4].innerHTML = results[i - 1].mobo

                table.rows[i].cells[5].className = "tdPrice"
                table.rows[i].cells[5].innerHTML = results[i - 1].price
                table.rows[i].cells[6].className = "tdPrice"
                table.rows[i].cells[6].innerHTML = results[i - 1].budgetTotal - results[i - 1].price

                table.rows[i].cells[7].className = "tdScore"
                table.rows[i].cells[7].innerHTML = results[i - 1].score

                table.rows[i].cells[8].className = "tdOther"
                table.rows[i].cells[8].innerHTML =
                    getSystemWatts(
                        data,
                        results[i - 1].cpu == "" ? originalSystemCpu : results[i - 1].cpu,
                        results[i - 1].gpu == "" ? originalSystemGpu : results[i - 1].gpu,
                        results[i - 1].gpuCount == "" ? originalSystemGpuCount : results[i - 1].gpuCount == "1 + 1" ? 2 : results[i - 1].gpuCount
                    )
            }

            if (showAlerts && results.length == 0) {
                alert("No upgrades found.")
            }
        }
    </script>
    <script id="Part Replacer">
        var partReplacerResults
        function PartReplacerGetParts() {
            var showAlerts = true

            var form = document.getElementById('formPartReplacer')
            var table = document.getElementById('tablePartReplacerResults')
            var tableCells = 9
            resetResultsTable(table, 0, tableCells)

            var budgetTotal = Number(form.inputPartReplacerBudget.value)
            var budgetReserved = numberOrDefault(form.inputPartReplacerReservedBudget.value, 0)
            var resultsRequested = numberOrDefault(form.inputPartReplacerResultsRequested.value, 200)

            var originalSystemCase = form.inputPartReplacerOriginalSystemCase.value
            var originalSystemM2 = form.inputPartReplacerOriginalSystemM2.value

            var originalSystemCpu = form.inputPartReplacerOriginalSystemCpu.value
            var originalSystemCpuRequest = form.selectPartReplacerOriginalSystemCpuRequest.value

            var originalSystemGpu1 = form.inputPartReplacerOriginalSystemGpu1.value
            var originalSystemGpu1Request = form.selectPartReplacerOriginalSystemGpu1Request.value

            var originalSystemGpu2 = form.inputPartReplacerOriginalSystemGpu2.value
            var originalSystemGpu2Request = form.selectPartReplacerOriginalSystemGpu2Request.value

            var originalSystemMobo = form.inputPartReplacerOriginalSystemMobo.value
            var originalSystemMoboRequest = form.selectPartReplacerOriginalSystemMoboRequest.value

            var alertMessage = ""
            if (!isLevelSet()) {
                alertMessage = "Select \"All Parts Unlocked\", or set a Level and % Through."
            } else if (isNaN(budgetTotal) || budgetTotal == 0) {
                alertMessage = "Budget is required."
            } else if (!data.cpus[originalSystemCpu]) {
                alertMessage = "CPU not found."
            } else if (originalSystemGpu1 != "" && !data.gpus[originalSystemGpu1]) {
                alertMessage = "GPU 1 not found."
            } else if (originalSystemGpu2 != "" && !data.gpus[originalSystemGpu2]) {
                alertMessage = "GPU 2 not found."
            } else if (originalSystemGpu1 == "" && originalSystemGpu2 == "") {
                alertMessage = "At least 1 GPU is required."
            } else if (originalSystemGpu1 != "" && !cpuSupportsGpu(originalSystemCpu, originalSystemGpu1)) {
                alertMessage = "CPU does not support GPU 1."
            } else if (originalSystemGpu2 != "" && !cpuSupportsGpu(originalSystemCpu, originalSystemGpu2)) {
                alertMessage = "CPU does not support GPU 2."
            } else if (originalSystemGpu1 != "" && originalSystemGpu2 != "" && data.gpus[originalSystemGpu1].chipset != data.gpus[originalSystemGpu2].chipset) {
                alertMessage = "GPU chipsets must be the same."
            } else if (originalSystemGpu1 != "" && originalSystemGpu2 != "" && data.gpus[originalSystemGpu1].multiGPU == null) {
                alertMessage = "GPU 1 does not support Multi-GPU."
            } else if (originalSystemGpu1 != "" && originalSystemGpu2 != "" && data.gpus[originalSystemGpu2].multiGPU == null) {
                alertMessage = "GPU 2 does not support Multi-GPU."
            } else if (originalSystemGpu2Request == "AddDual" && originalSystemGpu2 != "") {
                alertMessage = "GPU 2 must be blank to use the request to Add Dual-GPU."
            } else if (!moboSupportsCpu(originalSystemMobo, originalSystemCpu)) {
                alertMessage = "Selected CPU and Motherboard are incompatible."
            } else if (originalSystemGpu1 != "" && originalSystemGpu2 != "" && !moboSupportsGpu(originalSystemMobo, originalSystemGpu1, 2)) {
                alertMessage = "Motherboard does not support this Multi-GPU type."
            } else if (originalSystemCase != "" && !data.pcCases[originalSystemCase]) {
                alertMessage = "Case not found."
            } else if (originalSystemCase != "" && !caseSupportsMobo(originalSystemCase, originalSystemMobo)) {
                alertMessage = "Case does not support motherboard."
            } else if (originalSystemCase != "" && originalSystemGpu1 != "" && !caseSupportsGpu(originalSystemCase, originalSystemGpu1, 1)) {
                alertMessage = "Case does not support GPU 1."
            } else if (originalSystemCase != "" && originalSystemGpu2 != "" && !caseSupportsGpu(originalSystemCase, originalSystemGpu2, 1)) {
                alertMessage = "Case does not support GPU 2."
            } else if (originalSystemCase != "" && originalSystemGpu1 != "" && originalSystemGpu2 != "" && !caseSupportsGpu(originalSystemCase, originalSystemGpu1, 2)) {
                alertMessage = "Case does not support these GPUs."
            } else if (originalSystemM2 != "" && !data.storages[originalSystemM2]) {
                alertMessage = "M.2 not found."
            } else if (originalSystemM2 != "" && !moboSupportsM2(originalSystemMobo, originalSystemM2)) {
                alertMessage = "Motherboard does not support this M.2."
            } else if (originalSystemCpuRequest == "" && originalSystemGpu1Request == "" && originalSystemGpu2Request == "" && originalSystemMoboRequest == "") {
                alertMessage = "At least 1 part must have a request."
            }
            if (alertMessage != "") {
                if (showAlerts) {
                    alert(alertMessage)
                }
                return false
            }

            partReplacerResults = []
            for (replaceCpu = 0; replaceCpu <= 1; replaceCpu++) {

                // Cpu: Skip scenarios when needing to replace but not replacing, or not needing to replace but replacing
                if ((originalSystemCpuRequest != "" && !replaceCpu) ||
                    (originalSystemCpuRequest == "" && replaceCpu)) {
                    continue
                }

                for (replaceGpu1 = 0; replaceGpu1 <= 1; replaceGpu1++) {

                    // Gpu1: Skip scenarios when needing to replace but not replacing, or not needing to replace but replacing
                    if ((originalSystemGpu1Request != "" && !replaceGpu1) ||
                        (originalSystemGpu1Request == "" && replaceGpu1)) {
                        continue
                    }

                    for (replaceGpu2 = 0; replaceGpu2 <= 1; replaceGpu2++) {

                        // Gpu2: Skip scenarios when needing to replace but not replacing, or not needing to replace but replacing
                        if ((originalSystemGpu2Request != "" && !replaceGpu2) ||
                            (originalSystemGpu2Request == "" && replaceGpu2)) {
                            continue
                        }

                        for (replaceMobo = 0; replaceMobo <= 1; replaceMobo++) {

                            // Mobo: Skip scenarios when needing to replace but not replacing, or cannot replace but replacing
                            if ((originalSystemMoboRequest != "" && !replaceMobo) ||
                                (originalSystemCpuRequest == "" && originalSystemMoboRequest == "" && replaceMobo)) {
                                continue
                            }

                            if (replaceCpu) {
                                for (newCpu in data.cpus) {
                                    if (replaceGpu1) {
                                        for (newGpu1 in data.gpus) {
                                            if (replaceGpu2) {
                                                for (newGpu2 in data.gpus) {
                                                    if (replaceMobo) {
                                                        for (newMobo in data.mobos) {
                                                            pushPartReplacerSolutionIfValid(
                                                                budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                                originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                                originalSystemCpu, newCpu, originalSystemGpu1, newGpu1, originalSystemGpu2, newGpu2, originalSystemMobo, newMobo)
                                                        }
                                                    }
                                                    else {
                                                        pushPartReplacerSolutionIfValid(
                                                            budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                            originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                            originalSystemCpu, newCpu, originalSystemGpu1, newGpu1, originalSystemGpu2, newGpu2, originalSystemMobo, "")
                                                    }
                                                }
                                            }
                                            else {
                                                if (replaceMobo) {
                                                    for (newMobo in data.mobos) {
                                                        pushPartReplacerSolutionIfValid(
                                                            budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                            originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                            originalSystemCpu, newCpu, originalSystemGpu1, newGpu1, originalSystemGpu2, "", originalSystemMobo, newMobo)
                                                    }
                                                }
                                                else {
                                                    pushPartReplacerSolutionIfValid(
                                                        budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                        originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                        originalSystemCpu, newCpu, originalSystemGpu1, newGpu1, originalSystemGpu2, "", originalSystemMobo, "")
                                                }
                                            }
                                        }
                                    }
                                    else {
                                        if (replaceGpu2) {
                                            for (newGpu2 in data.gpus) {
                                                if (replaceMobo) {
                                                    for (newMobo in data.mobos) {
                                                        pushPartReplacerSolutionIfValid(
                                                            budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                            originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                            originalSystemCpu, newCpu, originalSystemGpu1, "", originalSystemGpu2, newGpu2, originalSystemMobo, newMobo)
                                                    }
                                                }
                                                else {
                                                    pushPartReplacerSolutionIfValid(
                                                        budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                        originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                        originalSystemCpu, newCpu, originalSystemGpu1, "", originalSystemGpu2, newGpu2, originalSystemMobo, "")
                                                }
                                            }
                                        }
                                        else {
                                            if (replaceMobo) {
                                                for (newMobo in data.mobos) {
                                                    pushPartReplacerSolutionIfValid(
                                                        budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                        originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                        originalSystemCpu, newCpu, originalSystemGpu1, "", originalSystemGpu2, "", originalSystemMobo, newMobo)
                                                }
                                            }
                                            else {
                                                pushPartReplacerSolutionIfValid(
                                                    budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                    originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                    originalSystemCpu, newCpu, originalSystemGpu1, "", originalSystemGpu2, "", originalSystemMobo, "")
                                            }
                                        }
                                    }
                                }
                            }
                            else {
                                if (replaceGpu1) {
                                    for (newGpu1 in data.gpus) {
                                        if (replaceGpu2) {
                                            for (newGpu2 in data.gpus) {
                                                if (replaceMobo) {
                                                    for (newMobo in data.mobos) {
                                                        pushPartReplacerSolutionIfValid(
                                                            budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                            originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                            originalSystemCpu, "", originalSystemGpu1, newGpu1, originalSystemGpu2, newGpu2, originalSystemMobo, newMobo)
                                                    }
                                                }
                                                else {
                                                    pushPartReplacerSolutionIfValid(
                                                        budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                        originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                        originalSystemCpu, "", originalSystemGpu1, newGpu1, originalSystemGpu2, newGpu2, originalSystemMobo, "")
                                                }
                                            }
                                        }
                                        else {
                                            if (replaceMobo) {
                                                for (newMobo in data.mobos) {
                                                    pushPartReplacerSolutionIfValid(
                                                        budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                        originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                        originalSystemCpu, "", originalSystemGpu1, newGpu1, originalSystemGpu2, "", originalSystemMobo, newMobo)
                                                }
                                            }
                                            else {
                                                pushPartReplacerSolutionIfValid(
                                                    budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                    originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                    originalSystemCpu, "", originalSystemGpu1, newGpu1, originalSystemGpu2, "", originalSystemMobo, "")
                                            }
                                        }
                                    }
                                }
                                else {
                                    if (replaceGpu2) {
                                        for (newGpu2 in data.gpus) {
                                            if (replaceMobo) {
                                                for (newMobo in data.mobos) {
                                                    pushPartReplacerSolutionIfValid(
                                                        budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                        originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                        originalSystemCpu, "", originalSystemGpu1, "", originalSystemGpu2, newGpu2, originalSystemMobo, newMobo)
                                                }
                                            }
                                            else {
                                                pushPartReplacerSolutionIfValid(
                                                    budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                    originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                    originalSystemCpu, "", originalSystemGpu1, "", originalSystemGpu2, newGpu2, originalSystemMobo, "")
                                            }
                                        }
                                    }
                                    else {
                                        if (replaceMobo) {
                                            for (newMobo in data.mobos) {
                                                pushPartReplacerSolutionIfValid(
                                                    budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                    originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                    originalSystemCpu, "", originalSystemGpu1, "", originalSystemGpu2, "", originalSystemMobo, newMobo)
                                            }
                                        }
                                        else {
                                            pushPartReplacerSolutionIfValid(
                                                budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
                                                originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
                                                originalSystemCpu, "", originalSystemGpu1, "", originalSystemGpu2, "", originalSystemMobo, "")
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }

            var results = partReplacerResults

            results.sort(sortByPrice)
            results = limitResultsToFirstLastAndRandomMiddle(results, resultsRequested)
            results.sort(sortByPrice)

            resetResultsTable(table, results.length, tableCells)

            for (i = 1; i < results.length + 1; i++) {
                table.rows[i].cells[0].className = "tdCpu"
                table.rows[i].cells[0].innerHTML = results[i - 1].cpu

                table.rows[i].cells[1].className = "tdGpu1Type"
                table.rows[i].cells[1].innerHTML = results[i - 1].gpu1Type
                table.rows[i].cells[2].className = "tdGpu1Part"
                table.rows[i].cells[2].innerHTML = results[i - 1].gpu1

                table.rows[i].cells[3].className = "tdGpu2Type"
                table.rows[i].cells[3].innerHTML = results[i - 1].gpu2Type
                table.rows[i].cells[4].className = "tdGpu2Part"
                table.rows[i].cells[4].innerHTML = results[i - 1].gpu2

                table.rows[i].cells[5].className = "tdMobo"
                table.rows[i].cells[5].innerHTML = results[i - 1].mobo

                table.rows[i].cells[6].className = "tdPrice"
                table.rows[i].cells[6].innerHTML = results[i - 1].price
                table.rows[i].cells[7].className = "tdPrice"
                table.rows[i].cells[7].innerHTML = results[i - 1].budgetTotal - results[i - 1].price

                table.rows[i].cells[8].className = "tdOther"
                table.rows[i].cells[8].innerHTML =
                    getSystemWattsExactParts(
                        data,
                        results[i - 1].cpu == "" ? originalSystemCpu : results[i - 1].cpu,
                        results[i - 1].gpu1 == "" ? originalSystemGpu1 : results[i - 1].gpu1,
                        results[i - 1].gpu2 == "" ? originalSystemGpu2 : results[i - 1].gpu2
                    )
            }

            if (showAlerts && results.length == 0) {
                alert("No replacements found.")
            }
        }
        function pushPartReplacerSolutionIfValid(
            budgetTotal, budgetReserved, originalSystemCase, originalSystemM2,
            originalSystemCpuRequest, originalSystemGpu1Request, originalSystemGpu2Request, originalSystemMoboRequest,
            originalSystemCpu, newCpu, originalSystemGpu1, newGpu1, originalSystemGpu2, newGpu2, originalSystemMobo, newMobo
        ) {
            var budgetForParts = budgetTotal - budgetReserved
            var partsPrice = 0
            var newGpu1Type = ""
            var newGpu2Type = ""
            if (newCpu != "") {
                if (originalSystemCpuRequest == "Fix" &&
                    originalSystemCpu != newCpu &&
                    data.cpus[newCpu].partRankingScore <= data.cpus[originalSystemCpu].partRankingScore
                ) {
                    return false
                }
                if (originalSystemCpuRequest == "Upgrade" &&
                    data.cpus[newCpu].partRankingScore <= data.cpus[originalSystemCpu].partRankingScore
                ) {
                    return false
                }

                partsPrice += data.cpus[newCpu].price
            }
            if (newGpu1 != "") {
                if (originalSystemGpu1Request == "Fix" &&
                    originalSystemGpu1 != newGpu1 &&
                    data.gpus[newGpu1].partRankingScore <= data.gpus[originalSystemGpu1].partRankingScore
                ) {
                    return false
                }
                if (originalSystemGpu1Request == "Upgrade" &&
                    data.gpus[newGpu1].partRankingScore <= data.gpus[originalSystemGpu1].partRankingScore
                ) {
                    return false
                }
                if (originalSystemCase != "" && !caseSupportsGpu(originalSystemCase, newGpu1, 1)) {
                    return false
                }

                partsPrice += data.gpus[newGpu1].price
                newGpu1Type = data.gpus[newGpu1].gpuType
            }
            if (newGpu2 != "") {
                if (originalSystemGpu2Request == "Fix" &&
                    originalSystemGpu2 != newGpu2 &&
                    data.gpus[newGpu2].partRankingScore <= data.gpus[originalSystemGpu2].partRankingScore
                ) {
                    return false
                }
                if (originalSystemGpu2Request == "Upgrade" &&
                    data.gpus[newGpu2].partRankingScore <= data.gpus[originalSystemGpu2].partRankingScore
                ) {
                    return false
                }
                if (originalSystemGpu2Request == "AddDual" &&
                    originalSystemGpu1Request == "Upgrade" &&
                    data.gpus[newGpu2].partRankingScore <= data.gpus[originalSystemGpu1].partRankingScore
                ) {
                    return false
                }
                if (originalSystemCase != "" && !caseSupportsGpu(originalSystemCase, newGpu2, 1)) {
                    return false
                }

                partsPrice += data.gpus[newGpu2].price
                newGpu2Type = data.gpus[newGpu2].gpuType
            }
            if (newMobo != "") {
                if (originalSystemMoboRequest == "Fix" &&
                    originalSystemMobo != newMobo &&
                    data.mobos[newMobo].price < data.mobos[originalSystemMobo].price
                ) {
                    return false
                }
                if (originalSystemMoboRequest == "Upgrade" &&
                    data.mobos[newMobo].price <= data.mobos[originalSystemMobo].price
                ) {
                    return false
                }
                if (originalSystemCase != "" && !caseSupportsMobo(originalSystemCase, newMobo)) {
                    return false
                }
                if (originalSystemM2 != "" && !moboSupportsM2(newMobo, originalSystemM2)) {
                    return false
                }

                partsPrice += data.mobos[newMobo].price
            }

            if (partsPrice > budgetForParts) {
                return false
            }

            evalCpu = (newCpu == "" ? originalSystemCpu : newCpu)
            evalGpu1 = (newGpu1 == "" ? originalSystemGpu1 : newGpu1)
            evalGpu2 = (newGpu2 == "" ? originalSystemGpu2 : newGpu2)
            evalMobo = (newMobo == "" ? originalSystemMobo : newMobo)

            evalGpuCount = ((evalGpu1 == "" ? 0 : 1) + (evalGpu2 == "" ? 0 : 1))

            if (!moboSupportsCpu(evalMobo, evalCpu)) {
                return false
            }

            if (evalGpu1 != "" && evalGpu2 != "") {
                if ((data.gpus[evalGpu1].multiGPU == "" || data.gpus[evalGpu2].multiGPU == "") ||
                    (data.gpus[evalGpu1].multiGPU != data.gpus[evalGpu2].multiGPU) ||
                    (data.gpus[evalGpu1].chipset != data.gpus[evalGpu2].chipset) ||
                    (evalGpu1 != "" && !cpuSupportsGpu(evalCpu, evalGpu1)) ||
                    (evalGpu2 != "" && !cpuSupportsGpu(evalCpu, evalGpu2)) ||
                    (!moboSupportsGpu(evalMobo, evalGpu1, evalGpuCount)) ||
                    (originalSystemCase != "" && !caseSupportsGpu(originalSystemCase, evalGpu1, 2)) ||
                    (originalSystemCase != "" && !caseSupportsGpu(originalSystemCase, evalGpu2, 2))) {
                    return false
                }
            }

            partReplacerResults.push(partsForReplacer(newCpu, newGpu1Type, newGpu1, newGpu2Type, newGpu2, newMobo, budgetTotal, budgetReserved, partsPrice))
        }
    </script>
    <script id="History & Saves">
        function saveBuild(pcCase, cpu, ramChannel, ramSpeed, ram, gpuCount, gpuType, gpu, mobo, price, budgetleft, score, systemWatts, type, comment) {
            sessionStorage.setItem(new Date().getTime(), JSON.stringify({
                "pcCase": pcCase,
                "cpu": cpu,
                "ramChannel": ramChannel,
                "ramSpeed": ramSpeed,
                "ram": ram,
                "gpuCount": gpuCount,
                "gpuType": gpuType,
                "gpu": gpu,
                "mobo": mobo,
                "price": price,
                "budgetleft": budgetleft,
                "score": score,
                "systemWatts": systemWatts,
                "type": type,
                "comment": comment
            }))
        }
        function savePcBuild(id, type, comment) {

            type = type
            comment = comment

            pcCase = id.cells[0].innerHTML
            cpu = id.cells[1].innerHTML
            ramChannel = id.cells[2].innerHTML
            ramSpeed = id.cells[3].innerHTML
            ram = id.cells[4].innerHTML
            gpuCount = id.cells[5].innerHTML
            gpuType = id.cells[6].innerHTML
            gpu = id.cells[7].innerHTML
            mobo = id.cells[8].innerHTML
            price = id.cells[9].innerHTML
            budgetleft = id.cells[10].innerHTML
            score = id.cells[11].innerHTML
            systemWatts = id.cells[12].innerHTML

            saveBuild(pcCase, cpu, ramChannel, ramSpeed, ram, gpuCount, gpuType, gpu, mobo, price, budgetleft, score, systemWatts, type, comment)
        }
        function updateHistory() {
            resetResultsTable(document.getElementById('table3DMarkScoreCalculatorHistory'), 0, 0)
            resetResultsTable(document.getElementById('tableBuildMakerSaves'), 0, 0)

            var list = Object.keys(sessionStorage)
            list.forEach(function (item) {
                var a = JSON.parse(sessionStorage[item])
                if (a.type == "div3DMarkScoreCalculatorForm") {
                    var table = document.getElementById('table3DMarkScoreCalculatorHistory')
                    table.insertRow(1)
                    for (i = 0; i < 9; i++) {
                        table.rows[1].insertCell(i)
                    }
                    table.rows[1].cells[0].className = "tdCpu"
                    table.rows[1].cells[0].innerHTML = a.cpu

                    table.rows[1].cells[1].className = "tdramChannel"
                    table.rows[1].cells[1].innerHTML = a.ramChannel
                    table.rows[1].cells[2].className = "tdRamSpeed"
                    table.rows[1].cells[2].innerHTML = a.ramSpeed

                    table.rows[1].cells[3].className = "tdGpuCount"
                    table.rows[1].cells[3].innerHTML = a.gpuCount
                    table.rows[1].cells[4].className = "tdGpuType"
                    table.rows[1].cells[4].innerHTML = a.gpuType
                    table.rows[1].cells[5].className = "tdGpuPart"
                    table.rows[1].cells[5].innerHTML = a.gpu

                    table.rows[1].cells[6].className = "tdPrice"
                    table.rows[1].cells[6].innerHTML = a.price

                    table.rows[1].cells[7].className = "tdScore"
                    table.rows[1].cells[7].innerHTML = a.score

                    table.rows[1].cells[8].className = "tdOther"
                    table.rows[1].cells[8].innerHTML = a.systemWatts
                } else if (a.type == "build") {
                    var table = document.getElementById('tableBuildMakerSaves')
                    table.insertRow(1)
                    for (i = 0; i < 14; i++) {
                        table.rows[1].insertCell(i)
                    }
                    table.rows[1].cells[0].className = "tdCase"
                    table.rows[1].cells[0].innerHTML = a.pcCase

                    table.rows[1].cells[1].className = "tdCpu"
                    table.rows[1].cells[1].innerHTML = a.cpu

                    table.rows[1].cells[2].className = "tdramChannel"
                    table.rows[1].cells[2].innerHTML = a.ramChannel
                    table.rows[1].cells[3].className = "tdRamSpeed"
                    table.rows[1].cells[3].innerHTML = a.ramSpeed
                    table.rows[1].cells[4].className = "tdRamPart"
                    table.rows[1].cells[4].innerHTML = a.ram

                    table.rows[1].cells[5].className = "tdGpuCount"
                    table.rows[1].cells[5].innerHTML = a.gpuCount
                    table.rows[1].cells[6].className = "tdGpuType"
                    table.rows[1].cells[6].innerHTML = a.gpuType
                    table.rows[1].cells[7].className = "tdGpuPart"
                    table.rows[1].cells[7].innerHTML = a.gpu

                    table.rows[1].cells[8].className = "tdMobo"
                    table.rows[1].cells[8].innerHTML = a.mobo

                    table.rows[1].cells[9].className = "tdPrice"
                    table.rows[1].cells[9].innerHTML = a.price
                    table.rows[1].cells[10].className = "tdPrice"
                    table.rows[1].cells[10].innerHTML = a.budgetleft

                    table.rows[1].cells[11].className = "tdScore"
                    table.rows[1].cells[11].innerHTML = a.score

                    table.rows[1].cells[12].className = "tdOther"
                    table.rows[1].cells[12].innerHTML = a.systemWatts
                    table.rows[1].cells[13].className = "tdOther"
                    table.rows[1].cells[13].innerHTML = a.comment
                }
            })
        }

        var currSaves = 0
        setInterval(function () {
            if (currSaves < sessionStorage.length) {
                currSaves = sessionStorage.length
                updateHistory()
            }
        }, 100)
    </script>

    <script id="Results Tables and Sorting">
        function resetResultsTable(table, dataRowsNeeded, cellsNeeded) {

            // Delete all rows except the header
            for (i = table.rows.length - 1; i >= 1; i--) {
                table.deleteRow(i)
            }

            // Create data rows
            for (i = 1; i < dataRowsNeeded + 1; i++) {
                table.insertRow(i)

                // Create cells
                for (a = 0; a < cellsNeeded; a++) {
                    table.rows[i].insertCell(a)
                }
            }
        }
        function limitResultsToFirstLastAndRandomMiddle(inputResults, resultsRequested) {

            var results = []
            if (inputResults.length <= resultsRequested) {
                // Don't need to limit
                results = inputResults
            } else {
                // Clear the variable storing selected
                for (i = 0; i < inputResults.length; i++) {
                    inputResults[i].selected = false
                }

                // Select first
                results.push(inputResults[0])
                inputResults[0].selected = true

                // Select last
                results.push(inputResults[inputResults.length - 1])
                inputResults[inputResults.length - 1].selected = true

                resultsToGet = resultsRequested - 2
                while (resultsToGet > 0) {
                    i = getRandomIntInclusive(1, inputResults.length - 2)
                    if (!inputResults[i].selected) {
                        results.push(inputResults[i])
                        inputResults[i].selected = true
                        resultsToGet -= 1
                    }
                }
            }

            // Return results
            return results
        }
        function sortByPrice(a, b) {
            if (a.price < b.price) {
                return -1;
            }
            if (a.price > b.price) {
                return 1;
            }
            return 0;
        }
        function sortByPriceDesc(a, b) {
            if (a.price < b.price) {
                return 1;
            }
            if (a.price > b.price) {
                return -1;
            }
            return 0;
        }
        function sortByPriceAllParts(a, b) {
            if (a.priceAllParts < b.priceAllParts) {
                return -1;
            }
            if (a.priceAllParts > b.priceAllParts) {
                return 1;
            }
            return 0;
        }
        function sortByRandom(a, b) {
            var x = Math.random()
            var y = Math.random()
            if (x < y) {
                return -1;
            }
            if (x > y) {
                return 1;
            }
            return 0;
        }
        function getRandomIntInclusive(min, max) {
            min = Math.ceil(min);
            max = Math.floor(max);
            return Math.floor(Math.random() * (max - min + 1) + min); //The maximum is inclusive and the minimum is inclusive
        }
    </script>
</body>

</html>
