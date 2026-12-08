--!strict
-- TweenDirector
-- One coordinator per UI controller/screen. Call Destroy() when its owner ends.
-- Keys are scoped per target Instance. Reusing "open" for two different objects
-- cannot cancel the other object's tween.

local TweenService = game:GetService("TweenService")

type TweenGoals = { [string]: any }

type TweenRecord = {
	tween: Tween,
	completedConnection: RBXScriptConnection?,
	destroyingConnection: RBXScriptConnection?,
}

type TargetRecords = { [string]: TweenRecord }

type DirectorState = {
	_active: { [Instance]: TargetRecords },
	_destroyed: boolean,
}

local TweenDirector = {}
TweenDirector.__index = TweenDirector

type Director = typeof(setmetatable({} :: DirectorState, TweenDirector))

local function disconnect(connection: RBXScriptConnection?)
	if connection then
		connection:Disconnect()
	end
end

local function removeRecord(
	self: Director,
	instance: Instance,
	key: string,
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

	disconnect(record.completedConnection)
	record.completedConnection = nil
	disconnect(record.destroyingConnection)
	record.destroyingConnection = nil

	if cancelTween then
		record.tween:Cancel()
	end
end

function TweenDirector.new(): Director
	local state: DirectorState = {
		_active = {},
		_destroyed = false,
	}
	return setmetatable(state, TweenDirector) :: Director
end

-- Pass instance to cancel only that target. Omit it to cancel this key on all targets.
function TweenDirector.Cancel(self: Director, key: string, instance: Instance?)
	assert(type(key) == "string" and key ~= "", "key must be a non-empty string")

	if instance then
		local targetRecords = self._active[instance]
		local record = targetRecords and targetRecords[key]
		if record then
			removeRecord(self, instance, key, record, true)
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
			removeRecord(self, target, key, record, true)
		end
	end
end

function TweenDirector.Play(
	self: Director,
	key: string,
	instance: Instance,
	tweenInfo: TweenInfo,
	goals: TweenGoals,
	onCompleted: ((Enum.PlaybackState) -> ())?
): Tween?
	assert(type(key) == "string" and key ~= "", "key must be a non-empty string")
	assert(typeof(instance) == "Instance", "instance must be an Instance")
	assert(typeof(tweenInfo) == "TweenInfo", "tweenInfo must be TweenInfo")
	assert(type(goals) == "table" and next(goals) ~= nil, "goals must be a non-empty table")
	assert(onCompleted == nil or type(onCompleted) == "function", "onCompleted must be a function")

	if self._destroyed or instance.Parent == nil then
		return nil
	end

	self:Cancel(key, instance)

	-- Invalid properties should fail visibly at creation; do not hide programmer errors.
	local tween = TweenService:Create(instance, tweenInfo, goals)
	local targetRecords = self._active[instance]
	if not targetRecords then
		targetRecords = {}
		self._active[instance] = targetRecords
	end

	local record: TweenRecord = {
		tween = tween,
		completedConnection = nil,
		destroyingConnection = nil,
	}
	targetRecords[key] = record

	record.completedConnection = tween.Completed:Connect(function(playbackState)
		local active = self._active[instance]
		if not active or active[key] ~= record then
			return
		end

		removeRecord(self, instance, key, record, false)
		-- Cancellation is not completion; callers may update final state only on success.
		if playbackState == Enum.PlaybackState.Completed and onCompleted then
			onCompleted(playbackState)
		end
	end)

	record.destroyingConnection = instance.Destroying:Connect(function()
		removeRecord(self, instance, key, record, true)
	end)

	tween:Play()
	return tween
end

function TweenDirector.Destroy(self: Director)
	if self._destroyed then
		return
	end
	self._destroyed = true

	local pending: { { key: string, instance: Instance } } = {}
	for instance, targetRecords in pairs(self._active) do
		for key in pairs(targetRecords) do
			table.insert(pending, { key = key, instance = instance })
		end
	end

	for _, item in ipairs(pending) do
		self:Cancel(item.key, item.instance)
	end
end

return TweenDirector
