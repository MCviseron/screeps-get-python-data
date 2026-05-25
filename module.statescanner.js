/*
 * Module code goes here. Use 'module.exports' to export things:
 * module.exports.thing = 'a thing'
 *
 * You can import it from another modules like this:
 * var mod = require('module.statescanner')
 * mod.thing == 'a thing' // true
 */

module.exports = {
    run: function(controller) {
        // var spawn = ModuleFind.run()
        var room = controller.room.name
        var fix = 4

        if(Game.time % 20) return

        if(!Memory.stats[room]) {
            Memory.stats[room] = {}
        }
        if(!Memory.stats[room].maxCpu) {
            Memory.stats[room].maxCpu = Memory.stats[room].cpu
        }
        Memory.stats[room].gcl = ((Game.gcl.progress / Game.gcl.progressTotal) * 100).toFixed(fix)
        Memory.stats[room].gclLevel = Game.gcl.level
        Memory.stats[room].gpl = ((Game.gpl.progress / Game.gpl.progressTotal) * 100).toFixed(fix)
        Memory.stats[room].gplLevel = Game.gpl.level
        Memory.stats[room].cpu = Game.cpu.getUsed().toFixed(fix)
        if(Memory.stats[room].cpu > Memory.stats[room].maxCpu) {
            Memory.stats[room].maxCpu = Memory.stats[room].cpu
        }
        Memory.stats[room].roomEnergy = controller.room.energyAvailable
        Memory.stats[room].roomCapacityEnergy = controller.room.energyCapacityAvailable

        
    }
}