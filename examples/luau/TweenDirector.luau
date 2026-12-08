--!strict
-- TweenDirector: target-scoped, lifecycle-aware tween coordinator for Roblox UI.
-- Use one director per screen/controller and call :Destroy() when its owner is destroyed.
-- Reusing a key on different Instances never cancels another target's tween.

local TweenService = game:GetService("TweenService")

type TweenRecord = {
	tween: Tween,
	completed: RBXScriptConnection?,
	destroying: RBXScriptConnection?,
}

type TargetRecords = { [string]: TweenRecord }

local TweenDirector = {}
TweenDirector.__index = TweenDirector

type DirectorState = {
	_active: { [Instance]: TargetRecords },
	_destroyed: boolean,
}

type Director = typeof(setmetatable({} :: DirectorState, TweenDirector))

local function clearRecord(
	self: Director,
	key: string,
	instance: Instance,
	record: TweenRecord,
	cancelTween: boolean
)
	local targetRecords = self._active[instance]
	if not targetRecords or targetRecords[key] ~= record then
		return
	end

	targetRecords[key] = nil
	if next(targetRecords) == nil then
		self._active[instance] = nil
	end

	if record.completed then
		record.completed:Disconnect()
		record.completed = nil
	end
	if record.destroying then
		record.destroying:Disconnect()
		record.destroying = nil
	end

	if cancelTween then
		record.tween:Cancel()
	end
end

function TweenDirector.new(): Director
	local state: DirectorState = {
		_active = {},
		_destroyed = false,
	}
	return setmetatable(state, TweenDirector)
end

-- Pass an Instance to cancel only that target. Omit it to cancel this key
-- across all targets (the original Cancel(key) behaviour).
function TweenDirector.Cancel(self: Director, key: string, instance: Instance?)
	assert(type(key) == "string" and key ~= "", "key must be a non-empty string")

	if instance then
		local targetRecords = self._active[instance]
		local record = targetRecords and targetRecords[key]
		if record then
			clearRecord(self, key, instance, record, true)
		end
		return
	end

	local targets: { Instance } = {}
	for target, targetRecords in pairs(self._active) do
		if targetRecords[key] then
			table.insert(targets, target)
		end
	end

	for _, target in ipairs(targets) do
		local targetRecords = self._active[target]
		local record = targetRecords and targetRecords[key]
		if record then
			clearRecord(self, key, target, record, true)
		end
	end
end

function TweenDirector.Play(
	self: Director,
	key: string,
	instance: Instance,
	tweenInfo: TweenInfo,
	goals: { [string]: any },
	onCompleted: ((Enum.PlaybackState) -> ())?
): Tween?
	assert(type(key) == "string" and key ~= "", "key must be a non-empty string")
	assert(typeof(instance) == "Instance", "instance must be an Instance")
	assert(typeof(tweenInfo) == "TweenInfo", "tweenInfo must be TweenInfo")
	assert(type(goals) == "table", "goals must be a table")
	assert(onCompleted == nil or type(onCompleted) == "function", "onCompleted must be a function")

	if self._destroyed or instance.Parent == nil then
		return nil
	end

	self:Cancel(key, instance)

	local tween = TweenService:Create(instance, tweenInfo, goals)
	local targetRecords = self._active[instance]
	if not targetRecords then
		targetRecords = {}
		self._active[instance] = targetRecords
	end

	local record: TweenRecord = {
		tween = tween,
		completed = nil,
		destroying = nil,
	}
	targetRecords[key] = record

	record.completed = tween.Completed:Connect(function(playbackState)
		local active = self._active[instance]
		if not active or active[key] ~= record then
			return
		end

		clearRecord(self, key, instance, record, false)
		if onCompleted then
			onCompleted(playbackState)
		end
	end)

	record.destroying = instance.Destroying:Connect(function()
		clearRecord(self, key, instance, record, true)
	end)

	tween:Play()
	return tween
end

function TweenDirector.Destroy(self: Director)
	if self._destroyed then
		return
	end
	self._destroyed = true

	local pending = {}
	for instance, targetRecords in pairs(self._active) do
		for key in pairs(targetRecords) do
			table.insert(pending, { instance = instance, key = key })
		end
	end

	for _, item in ipairs(pending) do
		self:Cancel(item.key, item.instance)
	end
end

return TweenDirector
