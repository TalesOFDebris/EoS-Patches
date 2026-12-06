; Uncap Max HP from 999 (0x3E7) to MaxHpCap (default 9999 / 0x270F) for enemies, bosses,
; the player, and recruited allies in EoS (NA).
; Includes ARM9 stat/summary/save serialization (widening ground_monster.max_hp in
; CopyMonsterToStream/CopyMonsterFromStream from 10 bits to 16 bits, inside the existing
; 0x7F6B monster save chunk), overlay36 ModifyHpStat cap stub, and overlay29 dungeon/HUD caps.
; Note: widening saved max_hp from 10->16 bits changes the monster save bitstream layout.


.open "overlay_0036.bin", 0x023A7080
    .org 0x023D6200
    ModifyHpStatCapStub:
        ldr r3, [pc, #0]
        bx lr
        .word MaxHpCap
.close

.open "arm9.bin", 0x02000000
    .org 0x02054FD4 ; ModifyHpStat (LevelUp, Ground level-up, Sitrus Berry, Life Seed, Spinda Cafe)
        bl ModifyHpStatCapStub
    .org 0x020593AC ; CopyMonsterToStream (ground_monster.max_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x020594D4 ; CopyMonsterFromStream (ground_monster.max_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x020596AC ; SaveActiveTeamSlot (team_member.current_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x020596BC ; SaveActiveTeamSlot (team_member.max_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x02059978 ; LoadActiveTeamSlot (team_member.current_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x02059988 ; LoadActiveTeamSlot (team_member.max_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x0205B004 ; CreateMonsterSummaryFromTeamMember
        .word MaxHpCap
    .org 0x0205BE78 ; ReadHelperMonsterFromSave (ground_monster.max_hp: 10 bits -> 16 bits)
        mov r2, #0x10
    .org 0x0205C07C ; WriteHelperMonsterForSave (ground_monster.max_hp: 10 bits -> 16 bits)
        mov r2, #0x10
.close

.open "overlay_0029.bin", 0x022DC240
    .org 0x022E3DD0 ; MAX_HP_CAP (UpdateStatusIconFlags)
        .word MaxHpCap
    .org 0x022E8E54 ; UpdateTopScreenTeamStatus (party slots 0..3 max HP cap)
        .word MaxHpCap
    .org 0x022F8FF0 ; CreateMonsterSummaryFromEntity
        .word MaxHpCap
    .org 0x022FAD48 ; TryActivateNewFloorHpRestoration
        .word MaxHpCap
    .org 0x022FB674 ; HasLowHealth
        .word MaxHpCap
    .org 0x022FB838 ; ClampMonsterHpToMaxHp (unnamed func after IsHero)
        .word MaxHpCap
    .org 0x022FB91C ; ResetMonsterHpAndPp (unnamed func after IsHero)
        .word MaxHpCap
    .org 0x022FD310 ; SpawnMonster (max_hp_stat & initial hp clamp)
        .word MaxHpCap
    .org 0x02300814 ; MonsterHasQuarterHp
        .word MaxHpCap
    .org 0x023016A4 ; ShouldMonsterRunAway
        .word MaxHpCap
    .org 0x02301758 ; DisplayRunAwayIfTriggered
        .word MaxHpCap
    .org 0x02302A30 ; EnemyEvolution
        .word MaxHpCap
    .org 0x02302BFC ; LevelUpItemEffect (Joy Seed / Golden Seed HP delta)
        .word MaxHpCap
    .org 0x02303274 ; LevelUp (current HP clamp)
        .word MaxHpCap
    .org 0x023034C8 ; LevelDown (current HP clamp)
        .word MaxHpCap
    .org 0x02311814 ; TickStatusAndHealthRegen
        .word MaxHpCap
    .org 0x023152E0 ; MONSTER_HEAL_HP_MAX (TryRestoreHp)
        .word MaxHpCap
    .org 0x023155F4 ; TryIncreaseHp
        .word MaxHpCap
    .org 0x02318454 ; ApplyAquaRingHealing
        .word MaxHpCap
    .org 0x0231E8EC ; GetAiUseItemProbability
        .word MaxHpCap
    .org 0x02326400 ; DoMovePainSplit
        .word MaxHpCap
    .org 0x02327644 ; MAX_HP_CAP_MOVE_EFFECTS (DoMoveReversal)
        .word MaxHpCap
    .org 0x02327E8C ; DoMoveWaterSpout
        .word MaxHpCap
    .org 0x02328070 ; DoMoveRecoverHp
        .word MaxHpCap
    .org 0x02329238 ; DoMoveRecoverHpTeam
        .word MaxHpCap
    .org 0x0232B42C ; DoMoveEruption
        .word MaxHpCap
    .org 0x0232DF30 ; DoMoveDamageHpDependent
        .word MaxHpCap
    .org 0x0232E808 ; DoMoveTag0x1A7
        .word MaxHpCap
    .org 0x02335D48 ; DisplayUi: shift HP bar right (0x90 -> 0xA2) & cap bar width (0x70 -> 0x5A) for 4-digit HP
        mov r5, #0xA2
    .org 0x02335D88
        cmp r7, #0x5A
    .org 0x02335DA0
        mov r2, #0xA2
    .org 0x02335DB4
        movgt r7, #0x5A
        cmp r4, #0x5A
        movgt r4, #0x5A
        add r0, r4, #0xA2
    .org 0x02335E38
        add r0, r7, #0xA2
    .org 0x02335E40
        mov r3, #0xA2
    .org 0x02335F34 ; DisplayUi (dungeon top HUD max HP clamp)
        .word MaxHpCap
.close
